# K bracket v2 upload engineering report

Status: PASS.  This report is engineering evidence only; K was not computed or
frozen.

- entry: `k_bracket_real_v2_upload`
- plan SHA-256: `766dd3f02fefae95113616f4ba445c1657b9a07b847865efdc4d6e52bb45635a`
- runner SHA-256: `0745a4d96a424a93a2aff127e1ce3709ce80ee4508293c2d096827cf748f4046`
- fresh Opus review SHA-256: `59d22d2c99fec8b03d5403756038d9b48b4d1abef6431fb5903a32aaddb2490c`
- remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v2_20261106`
- remote status: `UPLOAD_VERIFIED`
- verified uploads: 262; every returned path/SHA equals the fixed upload plan
- transport stderr: empty (`e3b0c442…b855`)
- result envelope SHA-256: `2b2bfb77d53953eed7112cfd853047463c2844c5a7965540c8c4a38781474079`
- local start/end: `2026-11-05T18:19:43.572396+00:00` / `2026-11-05T18:20:15.178625+00:00`
- server start/end: `2026-11-05T18:17:05.942106+00:00` / `2026-11-05T18:17:36.132792+00:00`
- gate sample 1: load1 7.50, MemAvailable 47,447,740 KiB,
  I/O PSI some/full avg60 0.43/0.41, hard/conservative pass
- gate sample 2: load1 7.69, MemAvailable 45,308,168 KiB,
  I/O PSI some/full avg60 0.28/0.26, hard/conservative pass
- retry/cleanup/reconnect: none
- policy record-result: PASS; upload and read entries both locked afterward
- policy SHA-256 after record-result:
  `cc4aba0afd886f3715265ff5ac9091c7f5b03e4e73e9341572f3396d79ed9a02`

No numeric arrays, B, targets, DB, map, exclusions, GPU, A4 or training were
accessed.  The final read remains a separate one-shot action pending its own
fresh Opus PASS.
