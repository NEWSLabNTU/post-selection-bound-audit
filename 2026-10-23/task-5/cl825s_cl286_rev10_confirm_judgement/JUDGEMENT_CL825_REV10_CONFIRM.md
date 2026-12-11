# CL825 sealed judgement: reviewer side before the cross-family confirm review of revision 10

Written 2026-12-01 09:45 Taipei by review session "CL286读真值审查", before the dispatch was sent. Compared with the review when it returns.

## My judgement per question

1. Revision 10 diff. Implements properties 1-3. The kept-completed branch requires: received over the pipe, status completed, role/seed/epsilon/freeze/source equal, and sha256(document_bytes(receipt)) equal to the disk actual.json digest. The child writes actual.json with the same serialisation before sending (truth.py 59, 774-775). Zero-exit paths unchanged. Weakest point: a failure inside the parent's own check (OSError etc.) falls to stopped, which is the conservative direction. No MUST expected.
2. Evidence. Unit tests separate the branches with must-fail cases; matrix and F1 credit regression; S3 F2 shows refusal. Note: in F2 the refusal came from the run-level terminal guard (truth.py 328-329), not the per-role disk check at 322-326. The mutated disk file still parses as completed, so the per-role check would not catch it. The envelope check at 337-339 would also refuse. The refusal is therefore real but rests on a branch other than the one the dispatch wording named.
3. B3 r3. Closes M4, M5, M6, S4, S5 as written. Residual risk: compliance of other lines' tools is a procedure, not a mechanism.
4. Part B. Sufficient for M3: 33 items, digests equal config, headers present, parse failures zero.
5. CL821 dispositions. M1 rebuttal stands (measured peak RSS ~438 MB on N full-scale path; OOM is SIGKILL, not MemoryError). M4 downgrade stands (report rebuild is label-free).

## Probabilities

- Review returns CONFIRM with no new MUST: 0.55
- Review raises a new MUST against the revision 10 diff that would cost an access: 0.10
- Review notes that F2b was refused by the terminal guard rather than the per-role check: 0.35
- Review rejects my M1 rebuttal (keeps it MUST): 0.25
- Review rejects my M4 downgrade (keeps it MUST): 0.25
- Review finds a new hole in B3 r3: 0.35
- Review finds Part B insufficient for M3: 0.20
