# S3 one-invocation diagnostic plan

Authority: CL849 S3, digest 7f711d43160098d38e878cc25fe4b917d3e4a7c7e059b52f00ce212cb0c9509e; matching adjacent _2 PASS receipt checked before preparation.

Run once on the original Windows host with C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe (3.9.13). Load the stopped candidate unchanged. Derived entry diagnose.py SHA b434135ccf827ad37a002147c6ca11f0f8d1d56b2c517dc75081b444eb4f0775; instrumentation.py SHA 4b1c3751753414e02ec41c0ea73427bf763e6ed942fbab160e1a2def013dd3ca.

| Property | Positive observation | Must fail / limit |
|---|---|---|
| Preserve adverse evidence | before/after hashes of original c849 and candidate amendment04 match | Any original byte changed or missing |
| Same C_low semantics | Original exercise_child and fixture body, low reading 999, floor 1000, fixed cap, original candidate | Changed expected completed status, replaced hardlink/sync/publication success |
| Complete provenance | IPC receipt printed and saved before status assertion; operation wrappers preserve outcomes and catch original exception class, errno, winerror, path | Root-cause assertion from stopped alone is disallowed |
| Scope | Audit hook limits writes/mutations to s3_diag_01, reads to that root, candidate and interpreter/package roots | Any outside access is rejected, not retried |

Changes are confined to source-location wiring, error observation and selecting C_low instead of the full suite. The original directory_sync_observer remains: it substitutes a sentinel for directory descriptors and records directory fsync without performing an OS directory sync. It is not Linux durability evidence. Instrumentation wraps those pre-existing fixture operations without changing their behavior, and leaves file fsync, hardlink and publication real. Captured return code 1 from the unchanged C_low assertion is an anticipated diagnostic outcome, not an acceptance pass. If no error reproduces or evidence remains inconclusive, stop with that uncertainty. No repairs, rerun, full matrix or SSH are authorized here. Ancillary fresh output paths differ as explicitly required by S3.

The original full script had preceding tests and patch contexts; this diagnostic invokes only C_low under its existing descriptor fixture as specified by S3. No preceding acceptance case is rerun. Module identities are recorded before the invocation. Scope audit coverage limitations are reported separately.
