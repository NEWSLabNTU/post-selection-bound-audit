# Gate F re-audit — Gate S execution wrapper candidate

## Threat model correction

The inspected bounded writer does not spawn a converter child. ScenarioNet pickle
serialization is in memory; UniTraj HDF5 uses an in-memory core-driver image. The
normal writer path therefore does not require an OS sandbox against adversarial
code. The previous demand to confine an arbitrary writable child was an additional
assumption, not a frozen Gate F requirement.

The candidate wrapper narrows its API accordingly: it accepts already-materialized
ScenarioNet objects, exposes no shell-command/subprocess option, and writes audit
events through `RecordingTransaction`. This proves the writer boundary. It does not
claim that an unreviewed converter integration has no other writes.

## Implemented controls

- exact 15-recording stage cap, mechanically `15 * 8,000,000,000` bytes;
- the existing 0.90 TB ScenarioNet full-build budget remains a later ceiling and
  is not confused with the Gate S stage cap;
- all persistent payload, summary, mapping, manifest and audit-log files pass the
  existing pre-write hard-limit checks;
- bounded coordinator state, including the simultaneous old/new state during
  atomic replacement;
- one active transaction, no concurrent reservation;
- failed/crashed staging retains its reservation and blocks retry, so residue is
  neither silently deleted nor omitted from the peak;
- published outputs accumulate inside the 15-recording envelope;
- free space is recomputed before reservation, each artifact and publication;
- unknown staging directories, path traversal and symlink artifacts fail closed;
- no automatic cleanup or overwrite.

The existing server evidence already covers same-filesystem no-clobber rename,
fsync, st_blocks/allocation quantum, symlink rejection and HDF5 flush/close. It was
not repeated.

## Peak ledger

The candidate derives a per-recording allocation cap of 8,000,077,805 bytes from
the 8 GB file cap, the mechanically bounded maximum of 19 artifacts and 4095-byte
per-file allocation slack. Fifteen retained recordings are 120,001,167,075 bytes.
Atomic control-state replacement is 16,781,312 bytes; the fixed directory allowance
is 270,336 bytes. Total future writer-root peak is therefore 120,018,218,723 bytes.

At the archived same-filesystem snapshot (`df` free 8,647,771,299,840 bytes), the
required free space for this empty stage plus the 4 TB reserve is
4,120,018,218,723 bytes, leaving 4,527,753,081,117 bytes. Existing files are already
reflected in that `df` and are not deducted again. Later full builds, H5 and training
are not asserted zero; they are outside this run and require later ledgers.

## Verification

The new suite ran 9 tests: 8 passed, 0 failed, 1 Windows-only symlink skip. The
archived Linux test supplies that skipped evidence. An attempted rerun of the old
formal suite stalled again at its first test in the formal source directory and was
interrupted; this is the already known sandbox/file-lock behavior and produced no
new result. The prior isolated result remains 18 pass, 1 skip.

## Verdict

**Writer-boundary design: PASS. Gate S wrapper candidate: SYNTHETIC PASS. Formal
Gate F: REVIEW-READY, not yet PASS.**

Two facts prevent an unconditional formal PASS:

1. the candidate config is deliberately marked `CANDIDATE_NOT_USER_FROZEN`;
2. the actual ScenarioNet converter call site has not yet been bound to this
   in-process materialized-object API and hash-audited. Until that integration is
   reviewed, `nonwriter_remaining_peak_bytes=0` applies only to the wrapper process,
   not to the converter as a whole.

No DB, conversion, pilot, GPU, training, confirmation or sealed data was used.
