# K bounded-bracket upload engineering acceptance report v1

Status: **PASS**

This report covers only `k_bracket_real_v1_upload`. It does not authorize or
perform the numeric-array read, compute or freeze K, start A4, use a GPU, or
train a model.

## Fixed bindings

- request SHA-256: `2b3f2d3bd28b5c2aa97883bf74102114d99287385869d9770b62e0db9977fa56`
- upload plan SHA-256: `1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce`
- approval SHA-256: `a98a3453a9d2bfb67f048566858d426183f9dd54089fe46ec2821bf78cfdb291`
- runner SHA-256: `569690e5f5e8bdb9e6fbe3856264ba36cd701c41c3a8df61200c7b9cc00ba544`
- cross-family operational review SHA-256: `9bb5d77bd5288da0f3f84e55d12f131709362132e9fb35a062a9d551eb5d2b7a`
- remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`

## Execution and ordering

- runner was launched once with `shell=False`; no retry, cleanup or automatic reconnect occurred.
- local runner interval: `2026-11-06T01:03:02.781663+08:00` to `2026-11-06T01:03:34.813570+08:00`.
- server interval: `2026-11-06T01:00:25.627400+08:00` to `2026-11-06T01:00:55.811824+08:00`.
- after the runner returned, gate close completed before any execution evidence was read.
- init/open/close/result audit SHA-256 values: `ee1cdf45767480cd05213411d212fd9a018a0b892ed17b74f6d3a72f1bfb3fc3`, `ecf6bb1f94a1918c29a8f5caa60bf61863938f064c7f7ff40bbdbafaae90fc3e`, `5e8b8c38f397a722ab6e4acc8f564c6803c1efd8626ae92f33f7c86c67ecda3a`, `096f6a9255ddc9cb3f4dfba50c5b0721ea67faadebd311067d6a1643143ea8fa`.

## Acceptance evidence

- runner summary status: `PASS`; remote status: `UPLOAD_VERIFIED`.
- stderr: `0 B`, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- expected uploads: `261`; verified uploads: `261`; missing/extra/SHA mismatch: `0/0/0`.
- the reviewed remote path wrote each file exclusively, applied mode `0400`, and then required a plain non-symlink file, `st_nlink == 1`, and matching readback SHA before emitting `verified_uploads`.
- gate sample 1: load1 `9.46`, MemAvailable `41,236,244 KiB`, I/O PSI some/full avg60 `0.02/0.02`; hard and conservative PASS.
- gate sample 2: load1 `8.61`, MemAvailable `40,968,480 KiB`, I/O PSI some/full avg60 `0.03/0.03`; hard and conservative PASS.
- local summary SHA-256: `02931ef302f5ea3627cfe8c00a10ebc6aca171964379c80b693202233a4ceb82`.
- stdout SHA-256: `ee1aab8f6a1116d0934dd6b71cbd544e0ed30cbeb00c38c95c1d3cf6c9d86485`.

## Final policy state

- result recorded as `PASS`, attempts started `1`.
- real policy SHA-256: `8b9ae8a57abf4701010161786a37efb9b5d91413b35a7c1dea218f82445afdd7`.
- `execution_forbidden=true`, all authorization switches false, and active action/approval null.
- `read2-final-20261105-hold` remains active and unreleased.
- `K_frozen=false`.

The separate `read` action remains uninitialized and requires a new explicit
user approval.
