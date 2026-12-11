# Gate S execution-wrapper feasibility audit

## Verified server capability

`bwrap` is installed at `/usr/bin/bwrap`; unprivileged user+mount namespaces work.
In the retained-then-corrected synthetic test directory
`.gate_f_fs_test_bwrap_20261022T111444Z`, a child could write its explicitly bound
`write/inside` file, while a write to the task root outside that bind failed. The
child exited 2 because of the denied outside write; the outside file did not exist.
The exact test directory was then removed and confirmed absent.

This proves a real path boundary, not merely an environment-variable convention.

## Why the current adapter is still insufficient for an untrusted child

The ext4 mount has no evidenced project quota for a per-recording staging subtree.
`bwrap` controls *where* a child writes, not the cumulative bytes it can write in
that allowed subtree. Polling `st_blocks`, RLIMIT_FSIZE, file-count limits and a
post-run scan cannot provide the frozen protocol's pre-write aggregate guarantee:
a child can create multiple files between polls or write sequential files under the
per-file limit.

Also, 15 x 8 GB = 120 GB covers only fifteen recording caps. Directory allocation,
control metadata, logs and failed retained staging are additional unless charged
inside those recording transactions. Multiplication alone does not prove the stage
peak. Failed staging must remain counted until explicitly resolved; concurrency is
already prohibited by the adapter lock.

## Minimum sound architecture

1. Run the converter/dependency worker in `bwrap` with root read-only and no writable
   ext4 path. Give it only a separately capped temporary filesystem for tmp/cache.
2. Return serialized scenario bytes and accounting metadata to the trusted parent
   through a pipe/socket.
3. Only the trusted parent may hold the writable bind to recording staging, and it
   must write exclusively through `RecordingTransaction.write_bytes` and commit.
4. Stream stdout/stderr to the client or pass it through a parent-owned capped
   artifact writer. Unknown accounting classes fail closed.
5. Before every recording, recompute allocated bytes of published plus retained
   failed staging and apply the dynamic `df` requirement. The active reservation,
   manifest, allocation rounding and control-log cap must be included.

The current ScenarioNet converter has not yet been refactored into this worker/parent
boundary. Doing so is code integration work, not a wrapper flag. Without it, claiming
all implicit library writes are hard-bounded would be false.

## Verdict

Path isolation: PASS. Aggregate unknown-write hard limit: NOT IMPLEMENTED. Formal
Gate F remains NOT PASSED. No pilot should be authorized yet.
