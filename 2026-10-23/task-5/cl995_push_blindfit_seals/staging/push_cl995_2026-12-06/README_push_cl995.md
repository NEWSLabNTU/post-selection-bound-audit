# Push CL995 (2026-12-06): seal digests of the held-out round-2 blind final fit

This folder fixes, with an external timestamp, the identities of the three sealed blind-final-fit handoffs
(AutoBot systems 20261006, 20261007, 20261008) produced by the frozen fit entry v5 (executable manifest
8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2) on 2026-12-06.

- receipts/: the three public receipts. Each names its binding, code manifest, input digests, fold counts and the
  SHA-256 of the sealed handoff (handoff_sha256). All three are SUCCESS on the first launch.
- release/: the three release files the entry checked before constructing any truth reader.
- bindings/: the three bindings named in the receipts and in the owner's signed release sheet.
- signature/: the owner's signature (2026-12-06 10:53, UTC+08:00) and the signed release sheet.
- records/: the executor's report and the reviewer's gate record.

The sealed handoffs themselves are not in this folder. According to the executor's report they stay on the lab server
with all permissions removed and have not been opened; under the registered plan they are first read by the label-free
apply entry after the 7b approval. No data, predictions, labels or truth are in this folder.
