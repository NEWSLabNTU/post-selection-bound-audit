# Revision 12 local unit acceptance

Authority: CL849 r2 with S1 and S2. This file records local unit criteria before execution. Candidate source SHA-256: truth b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611, runtime 92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d. Test: amendment04_revision12_candidate/amendment04/tests/test_capacity_revision12.py (359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027).

| Property | Positive and negative controls | Required observation |
|---|---|---|
| 1, 5 | Measured B1 dominates at 475235563 bytes; multiply by five. Both volumes exactly at floor plus reserve. Lower only one volume by one. | Admit equality. Refuse either short volume with CapacityRefusal. Compare synthetic evidence hashes before and after these calls. |
| 2 | Fixed B = 67108864; A1 three-file measured maximum 9444798 (five times this is 47223990). Count exact serialized payload, reference and receipt in bytes. | Accept B and reject B+1. Under low capacity complete a C role with the real persistence/receipt code and an empty continuation. A small test-only budget induces the oversized stopped branch. |
| 4 | Empty truth run ending failed/capacity_refused. Failed preflight; completed truth run; single draft, opened, interrupted, or stopped actual. | Accept the first two truth cases; refuse every listed negative. Candidate reads are checked for synthetic file-content differences. Durable nonzero exit/ack regressions run in the separate matrix. |
| 6 | Inject ENOSPC in continuation publication alone, or after an original role fault. | Both receipts are stopped. Preserve the original error and allocate a separate field for the write failure when both exist. No result reference is created. |
| 7 | Exercise the runtime writer for draft and opened markers. | Sync file, open directory, sync directory, close directory, in that order. The Windows fixture uses an instrumented directory descriptor; it does not attest Linux durability. |
| S2 | Inject write (including identical bytes), rename, and delete on each of six evidence kinds inside eligibility. | Audit hook detects every injected operation. Original, unmodified eligibility returns its evidence error with all six files intact. |

The runner takes a fresh output directory under c849. The local temporary fault injection uses mock disk readings and synthetic unit objects. The separate Linux rehearsal covers real-stage ordering and durability. On the first verdict mismatch archive both streams and exit code, stop, and notify coordination.
