# CL1314 Wayformer WOMD: restricted issuer lookup

Result: no digest-bound 241 first-read issuer implementation was identifiable in the named local operator and handoff artifacts. This does not establish that the original operator has no such implementation outside those records. No API adapter, fake release, test rerun, server connection, real-input read, or deployment was performed.

- cl1312_wf_restricted_handoff/HOST_CONTRACT.txt, entry.py, bridge.py, custody.py: handoff contract and consumers; explicitly requires an externally authenticated in-process issuer and original supervisor. Transfer claims and completed endpoint receipts do not grant main first-read access.
- cl1314_wf_first/physical.py, native_provider.py, receipts.py: packed first-read source verification consumes original_cpu_runtime and original receipts; it does not supply the issuer.
- cl1314_keyan10/wf/parent.py, site.py: parent is a PC draft and delegates verification, live source attestation and private staging to the injected issuer.
- cl1314_wf9/wf9/operator9.py: pinned 241 CPU entry is scoped to the consumed WF9-CL1314-a01 exception operation, not to real eligibility or main first read.
- cl1314_wfo/entry/run.py: executable exists but is the independent WF-O-CL1307-a01 ORDER/REREAD producer, not the 241 consumer or authority.
- cl1216_wf_issuer_metadata/issuer_receipts_once.sh: prior dev-blind-fit administrative receipt probe, explicitly reports matching fields still need authentication. cl1303_custody_local_only/successor_check.py: local document successor checker, not authenticated process custody.

One concrete operator deliverable: provide the signed binding for the original 241 restricted CPU supervisor and its actual issuer factory (executable/import path plus SHA-256 for the loaded entry and factory) for this exact first-read purpose. It must identify the callable that atomically reserves the real per-seed access before yielding the original one-pass provider, and authenticate that provider identity, the resulting census/pass receipt and private reducer staging against the same reservation. Provide signature verification/routing and binding evidence only; do not supply private inputs or consume a reservation. Once an operator supplies that artifact, the prepared overlay can be re-bound and checked; WF9 or WF-O receipts alone do not satisfy it.
