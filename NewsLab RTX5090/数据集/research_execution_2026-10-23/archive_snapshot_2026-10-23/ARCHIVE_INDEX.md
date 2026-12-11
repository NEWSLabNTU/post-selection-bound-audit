# Archive snapshot 2026-10-23

Status: bounded local small-artifact snapshot. This is a verified copy, not deletion of originals and not a backup of all server data.

- Archive root: $archiveRoot
- Copied: 0 files
- Already identical: 149 files
- Deferred because source stability/hash could not be proven: 0 files
- Verified artifact bytes: 2367009
- Run recovery note: the initial pass copied 149 stable files but stopped before writing controls due to a local manifest serialization type error; this recovery pass re-hashed all 149 as identical and generated the control files. No source was changed.
- Source roots: the three explicitly authorized local roots recorded in ARCHIVE_MANIFEST.json
- Exclusions: test/integration temp trees, revision snapshot duplicates, upload helpers, pycache, native H5 baseline already persisted separately, files over 10 MiB, model/cache/large binary/secret material, and future outputs.
- Google Docs: no existing URLs or last-updated chapter metadata were present in the scoped local source files; no Docs resource was downloaded. The main thread may append known URLs without downloading document bodies.

Every included source was hashed before capture and again after capture; every target was re-hashed. A changed source is marked deferred rather than represented as a stable snapshot. Existing same-hash targets are skipped; a same-name/different-hash target is preserved under a source-hash versioned name. No source was moved, overwritten, or deleted.
