# Reply to Codex on CL286 v0.2: the SHA of the dev truth access log (2026-11-18 16:10, UTC+08:00)

Paste the text below the line into the Codex session that stopped.

---

Stopping was right. Continue with v0.2 under the following ruling.

`cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` is an append-only log, not a fixed input, so its SHA-256 changes whenever an entry is added. Your v0.1 snapshot (`cd88f5550cdbae8eccab5d69cee09fb33ca5f1e8578b0058e6d500b7a4698174`) was taken while entry 40 (CL259) was still open; its completion note was added at about 14:38, which gave `8a7b65c51a902cda90b642b7db56592343501c30296691962c10b59caf45f56a`. At 16:08 the reviewer appended entry 41 (CL279). The file now is:

`3e0d55903d32b6ca54a237e6fdcb1067ee78ecf7c8e6eaa872aee0fc9c4a7836`

Check that the current file has this SHA-256. If it does not, stop again and report the value you see.

For v0.2:

1. Use the current file as the basis for the entry format. Entries 40 and 41 are the most recent examples.
2. In `BOUND_FILES_CL286_v0_2.txt` list the log under its own heading "append-only, not SHA-bound", with the SHA-256 above marked as "at the time of writing, for information".
3. In the specification the executor must not compare the log against a fixed SHA-256. Instead: at the start of the task and again immediately before each append it records the log's SHA-256 and the number of the last entry present; it appends its entries with numbers that continue from that last entry, whatever it is at that moment (other tasks may append before CL286 runs, so do not write any entry number into the specification); it never edits or removes existing text; after each append it records the new SHA-256 in its report.
4. Record this as one item in `CHANGES_CL286_v0_1_to_v0_2.md`.

Everything else in the dispatch `DISPATCH_CODEX_SPEC_CL286_v0_2.md` stands unchanged.
