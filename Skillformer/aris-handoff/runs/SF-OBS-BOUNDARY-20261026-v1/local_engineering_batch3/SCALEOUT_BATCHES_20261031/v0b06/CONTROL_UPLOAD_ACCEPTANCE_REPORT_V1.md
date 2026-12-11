# v0b06 control-upload engineering acceptance

- Verdict: PASS.
- Runner action: exactly one `control-upload`; return code 0; no retry, cleanup, or reconnect.
- Local action interval: `2026-11-04T00:55:10.938691+08:00` to `2026-11-04T00:55:14.178669+08:00`.
- Summary status: `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`.
- Preflight: one sample; load1 14.09, MemAvailable 29,456,904 KiB, I/O PSI some/full 1.23/0.93; unchanged gates passed.
- Expected/uploaded FINAL records: 156/156.
- Every FINAL path and SHA exactly matches `control_upload_manifest.json`; every mode is 400 and every nlink is 1.
- stderr: 0 bytes.
- SUMMARY SHA-256: `2726e05c43a5d91d0180716275bbce6548fcfd0b20c587a8f44cb0397dbb146c`.
- stdout SHA-256: `b49ac21688eecec86b1479d66413f1d0c1d035820cbaae56891e4c1659d26df9`.
- Runner returned before gate close; gate was closed before execution evidence was read.
- This is an engineering upload result only. It does not authorize or claim extraction success.
