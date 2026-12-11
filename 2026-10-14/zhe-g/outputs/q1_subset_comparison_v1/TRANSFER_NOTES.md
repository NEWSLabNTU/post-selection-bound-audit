# Existing H cache transfer notes

Date: 2026-10-15 (Asia/Shanghai).

The full swap caches were not included in the earlier local H delivery. This
task needs exactly the stored complete.json and gains.npz pairs read by the
original H repaired analysis: SF 474 windows and WF 459 windows, 1,866 files,
21,267,108 bytes. Expected hashes and sizes come from the two archived H
analysis_r2/inputs_sha256 manifests. No alternative numerical source is used.

The first connection in the restricted environment failed DNS resolution. A
network-enabled read-only tar transfer then timed out after 300 seconds; its
own local SSH process was stopped and no cache file had yet been committed.
A separate read-only SSH check printed the fixed marker successfully. The
copy was changed to requests of at most 64 explicitly whitelisted files with
stdin closed. Each archive member is type/path/size/SHA256 checked before a
new local file is created. Already verified files can be retained across a
copy failure. Each local SSH PID is logged under local_logs/.

This is a transport retry only: no analysis, predictor forward, label
generation, server-side file write, deletion, or process control is performed
on the server. The frozen composition analysis is not rerun. Final transfer
status is recorded in inputs/H_CACHE_COPY_VERIFICATION.json.

The complete input bytes, new implementation, synthetic tests and this note
will be frozen before the first real subset comparison is evaluated.
