# CL1120 section B • acceptance plan
Scope is §2 and §4 of the supplied CL1120 dispatch. Both properties use read243.sh (41df028d65479cb40055d1ca7d99b28933eb3d0de64e4e6d001ac7d3fafde4f1) on 243 via ssh_log.py, then check.py (0d59569f7cdef60e05365c32a749bfb11d38f84868632ef8c574d1a4b0dce1f8) on PC against the logged response. No target count is used. All data inputs must match the hashes from CL999E or its pinned P1 index reference. Only these two projections and audit metadata are sent. No DB, census run, server writes or other splits.

|Item|Property and source|Pass case|One-field failure|
|---|---|---|---|
|A-1|Sorted unique fourth fields across the complete P1 gzip TSV, following CL999E assemble_exposure.py lines 139–143. LF text, report count and SHA-256, same bytes after transfer.|A and B on separate lines with source digest|Replace B by A with the metadata unchanged|
|A-2|All development authority keys, checked individually against recording, integer actual_anchor_timestamp_us and literal ego with pipe separators per ho7b_db_anchor_census.py lines 160, 235–247. Sort without deduplication. Report count, duplicate excess and SHA-256. Require matching server and PC metadata.|A plus timestamp 1 and ego with source digest|Change the timestamp to 2 in transit|

Before SSH, verify the dispatch, report and scripts. The original CL999E C59 log snapshot comprises ten calls including one unsent script entry. Supplement C17 records an appended eleventh line. Verify the prefix and the extra script separately. Stop on any unexpected identity discrepancy.
