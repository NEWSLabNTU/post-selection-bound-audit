# 上传 v2 第 2 次尝试：第 6 节独立验收

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 执行时间：2026-10-30 18:08:33–18:08:40（北京时间）
- 验收时间：2026-10-30 18:09:44（北京时间）
- 申请 SHA-256：`db0edeff9b4bfec1242eea29f447a3776995487bd933997c16754200e49d4711`
- 执行器 SHA-256：`14964b6479bddcc1d54b89297bf26155a22dca94170888313c98ade6e88fb6f5`
- 复审 077 回复 SHA-256：`29990fe77967899f1614f78df062162a03e7bccf9baed16b9f81fbe9d544d813`
- 结论：`PASS`

目录名 `UPLOAD_V2_ATTEMPT1` 是未修改执行器中的固定记录名。用户口径下这是第 2 次尝试；第 1 次在 Python 启动前失败，因此没有创建该目录。

## 执行与重新上锁

使用 PowerShell 调用运算符直接传入五个固定 argv token，没有使用 `cmd.exe`，也没有把子命令拼成字符串。外层 exit code 为 0。命令返回后、读取回执前，upload、server connection、server write 已重新设为 false；stat、地图和提取始终为 false。

## 第 6 节逐项核对

| 条件 | 证据 | 结果 |
|---|---|---|
| prepare、三次 scp、finalize 的直接 returncode | 五份 receipt 均为 0；`transport_error=null` | PASS |
| 所有步骤传输完整 | 五份 receipt 均为 `stream_complete=true` | PASS |
| stderr | 五份 stderr 均为 0 B | PASS |
| prepare 脚本原始字节 | 1,278 B；streamed SHA `2aa62c0caa2fe69653b0c54e8d840d2acf5593b39b64d1beb133ddadcab959c0` | PASS |
| finalize 脚本原始字节 | 3,091 B；streamed SHA `32d4e59f982f3cd476fecded356c3ffe153bd5d7a2b9825e2370511990dcec0a` | PASS |
| 三次 scp | 三步 exit 0、stdout/stderr 均空；服务器 finalize 回读 SHA 与执行前本地 SHA 一致 | PASS |
| stat 工具回读 | SHA `ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32`；2,982 B；`hard_links=1`；`mode=400` | PASS |
| 地图工具回读 | SHA `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294`；14,510 B；`hard_links=1`；`mode=400` | PASS |
| 监督器回读 | SHA `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f`；26,907 B；`hard_links=1`；`mode=400` | PASS |
| 回读文件新建并回读 | schema 正确；从 stdout 重建回读正文后 SHA 为 `d5f1642d87945a80d3d2e2bdf91d61c77703300ec8c5094b385dee10abe06d95`，与末行回读 SHA 一致 | PASS |
| prepare 预检 | load1 4.38；MemAvailable 44,248,964 KiB；I/O PSI some 1.00、full 0.92 | PASS |
| finalize 预检 | load1 4.51；MemAvailable 44,364,476 KiB；I/O PSI some 0.91、full 0.86 | PASS |
| 重试与清理 | `retry_performed=false`；`automatic_cleanup_performed=false` | PASS |

## 关键本地证据哈希

- `SUMMARY.json`：`e0aedf0d4c82fbc38691ae31fc0adef0acb9865d6bec0707d19ea183c9678dca`
- prepare receipt：`2a8532b796e87c2e06732a7e3dfd2fd6d143812328ee6995d8effaa8dbfd6d85`
- prepare stdout：`d8763647ef0e027c6409c33a9548fc9ae3efb75593daf23a5fe1b28ffb7e0ddc`
- 三次 scp receipt：`7487130ac1e9cd018eb6ef9adb54c87bb58a7d140203ba5e6a6e6d2a05720ad0`、`a72ba0befbf834938f3cb3374864b3f32af41a5569be13041e340e02a13e43be`、`629db2b1270c7027411c6ef207e41c805f0961270d1010b9e3f1ff128c6d9ca4`
- finalize receipt：`a41f8376c19c6e344bb9f47284dfc747ae24d0a9dfa78c7f272f74f8d0886cd1`
- finalize stdout：`693ae6015decd9767a931b8fd6c4a1a479739cc5e66deb2cba332e38b42e4438`

本验收只认定三件工具上传成功，不授权或执行 stat、地图复查、真实数据读取、mini、安装、GPU 或正式提取。
