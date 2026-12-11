# Schema-only preflight fresh review

Reviewer route: native fresh Codex; requested `gpt-6-astra`, effort `ultra`; actual served model identity not reported. Assurance is same-family provisional.

## Initial verdict: NO-GO

The first version was not approval-ready. The reviewer demonstrated locally that table-valued `pragma_table_xinfo(?)` on an FTS5 virtual table could read shadow/business rows despite `query_only=ON` and `trusted_schema=OFF`. Other blockers were unbounded schema/column/JSON reads, an alarm canceled before JSON output, acceptance of ancestor symlinks, an unstated `immutable=1` concurrency assumption, and lack of exact-row evidence binding the chosen DB to the registered train/development set. The four original tests proved non-emission of a row value, not non-reading.

Required fixes were: reject views and virtual/non-ordinary tables before any column introspection; use direct safely quoted `PRAGMA main.table_xinfo(...)` under restrictive authorizers; add explicit limits and a SQLite progress handler; keep the timeout through stdout flush; enforce the exact lexical path and reject all symlink components; compare DB identity/metadata and disclose remaining races; and authenticate the exact allowlist row and role exclusions before opening the DB.

## Final verdict: GO-WITH-NITS

The revised probe can be submitted to the user for approval; this does not authorize execution. Review was local only, with no SSH, network, real nuPlan DB access, or file modification by the reviewer.

The reviewer verified that ordinary tables, quoted/Unicode names, and generated columns pass the authorizer path, while views and FTS5 are rejected before field introspection and do not trigger shadow-table queries. Object, column, name, CREATE SQL, registration input, and JSON output limits fail closed. The SQLite progress handler and alarm cover the required path through stdout flush.

The fixed registration paths and CSV fields match the archived `lab_split_integrity_probe.py`. The current implementation reads each bounded registration file once, then hashes and parses the same bytes; it binds the exact member path, registered size, allowed role, and confirmation/sealed20 exclusions before opening the DB. Full-component symlink rejection, sidecar rejection, and before/after DB device/inode/size/mtime checks are present. Remaining immutable-file concurrency and physical-I/O limits are explicitly disclosed.

The Windows pipeline and remote argument ordering are valid for streaming the source without writing a remote script. Acceptance still requires SSH exit 0 plus a complete, schema-valid JSON result; an empty or truncated output is failure. The user must also confirm the selected extracted DB is static and has no concurrent writer.

Final reviewed SHA-256 values:

```text
probe     d7ec0fd6d1025057b49c70e9d1c0e860ab17c4553a1cf006695a1b750f1754fe
tests     d38f38e37e416ab0e06a97329c3101a03f1aca6322e6aa4b67a9241b63b9cbfc
contract  6efc4700da398d0daad489de8cccc1276450028e5a79c59c63baa9bf3b2ad7cc
```

Final addendum: GO-WITH-NITS remains valid after correcting “single process” to “single Python probe worker” and adding regression tests for registration-byte hash binding and sidecar rejection. Eleven local tests pass. Remote execution remains unauthorized.
