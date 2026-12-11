# v0r01 control-upload engineering acceptance

- Verdict: PASS.
- Runner action: exactly one `control-upload`; return code 0; no retry, cleanup, or reconnect.
- Local action interval: `2026-11-04T14:22:50.459528+08:00` to `2026-11-04T14:22:51.816890+08:00`.
- Summary status: `CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE`.
- Preflight: one sample; load1 4.53, MemAvailable 46,130,764 KiB, I/O PSI some/full 0.00/0.00; unchanged gates passed.
- Expected/uploaded FINAL records: 3/3.
- Every FINAL path and SHA exactly matches `control_upload_manifest.json`; every mode is 400 and every nlink is 1.
- stderr: 0 bytes.
- Stream complete: true; transport error: null.
- SUMMARY SHA-256: `4cb3f3c3c1e901b0ae3ec0a2b3a0208a05c8a74ea83007e8eaa839190d575418`.
- stdout SHA-256: `22a3147231328593a9b278b1a9d0a138bb3002e9132c1436ee353c5804cabdeb`.
- stderr SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Runner returned before gate close; gate was closed before execution evidence was read.
- This is an engineering upload result only. It does not authorize or claim extraction success.

