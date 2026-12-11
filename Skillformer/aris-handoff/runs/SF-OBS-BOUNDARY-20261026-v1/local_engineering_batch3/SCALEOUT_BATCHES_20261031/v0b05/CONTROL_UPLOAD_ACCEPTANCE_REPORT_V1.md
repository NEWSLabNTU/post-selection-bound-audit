# v0b05 control-upload engineering acceptance

- Verdict: PASS.
- Runner action: exactly one `control-upload`; return code 0; no retry, cleanup or reconnect.
- Summary status: `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`.
- Preflight: one sample; load1 9.45, MemAvailable 35,656,264 KiB, I/O PSI some/full 0.26/0.21; unchanged gates passed.
- Expected/uploaded FINAL records: 156/156.
- Every FINAL path and SHA exactly matches `control_upload_manifest.json`; every mode is 400 and every nlink is 1.
- stderr: 0 bytes.
- SUMMARY SHA-256: `e16555b4be5b0316dfd039b7a4e636aa0a3a0c67b77b89125a74f8824868e3af`.
- stdout SHA-256: `2a1c3d6f49e611c956912c5000807609253c7fea1b2ee47e373111f2e2607b8a`.
- Runner returned before gate close; gate was closed before execution evidence was read.
- This is an engineering upload result only. It does not authorize or claim extraction success.
