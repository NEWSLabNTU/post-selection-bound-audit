# v0r02f execution status report

## Outcome

`control-upload` attempt 1 is recorded `FAILED`. The single approved runner reached SSH, but the server closed the connection immediately. `batch-extract` was not opened or launched.

- Runner local interval: `2026-11-05T08:25:49.193920+08:00` to `2026-11-05T08:25:50.178426+08:00`.
- SSH outcome: return code `255`, `stream_complete=false`.
- Complete stderr: `Connection closed by 10.4.42.243 port 22`.
- Stdout bytes: `0`.
- Server-side interval: unavailable.
- Retry/cleanup/reconnect: none.

The incomplete evidence stream does not establish whether the remote payload reached preflight or first write. No claim of a clean remote no-write outcome is made. The occupancy hold `v0r02f-hold` remains active.

## Final policy state

- policy SHA-256: `5090a10b8cb27eba1e5c009c72a9b703cd12b741f4edc9d005f2356baa85a17a`
- `execution_forbidden=true`
- active action: null
- all authorization switches: false
- control-upload: one attempt, result `FAILED`
- batch-extract: zero attempts, `NOT_STARTED`

## Key evidence SHA-256

- approval context: `11aaccf9a72ef5ab404e7319143433ed9a4f0750271d5cfb4f7f14216b5aa225`
- control approval JSON: `eff932d919b5d1878a3b2bc022f1ffef539295a129efe0419f7f9617645459eb`
- VPN method/result: `ee8400ee255537c4347a9d3784617fff114c9c7e56f02ea1f027331a5dfc1baf`
- execution method: `fccb0b0b38227706b70910b96c050adf1086bb8dce4fe49b95e01d433846ebb5`
- init audit: `536110c4755b2dabfe3c4e80d80a94df92aed2032b42c016d26513792e0325b0`
- open audit: `a96adf81707ce271d2839e057a5067f928bcd0d470cca209f27035beb3f81a45`
- close audit: `919f69fadd70172c3df972073391851c5560f656ff69cea6abb42831dfc01ae9`
- record-result audit: `9fb86265fe7d6b99689d04f879990efddf840524c105a026401465f866e8bb14`
- failure report: `b6fd951a1e44f7e248de34ec9c713db34edadb87634e31c490b3e88ea3859134`
- stderr: `615d4dea2b946910495439aa3d73e13b19db52515baff50aaac428aa4642ec12`
- stdout: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- outcome: `a3ccbdde7eab3f34683085250b767208dae91184d168c436c5e879be170bdcbe`
- summary: `5eafb8061710b19f6d59c347541fa03fccb62852b72c309c0b5c5706a5d51807`
