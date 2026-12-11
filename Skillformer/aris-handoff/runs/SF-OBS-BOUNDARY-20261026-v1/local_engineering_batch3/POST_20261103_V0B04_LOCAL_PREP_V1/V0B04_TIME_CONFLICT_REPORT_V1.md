# v0b04 时间口径冲突报告 v1

状态：`LOCAL_BUNDLE_GENERATED / VALIDATORS_PASS / TIME_DECISION_REQUIRED / REQUEST_AND_INIT_NOT_FINALIZED / NOT_INITIALIZED / NOT_AUTHORIZED`。

## 已完成的本地准备

- V0 ledger revision 96，SHA-256 `8961cdb8b441bf496556dfe9686f32b9310fdfd9ab4dfa2c82db15b6b39aba2f`。
- 从 85 个 `NOT_STARTED` 中按字典序取前 25 个；24 个 Las Vegas、1 个 Pittsburgh。
- control upload script：`498,326 B < 1 MiB`，25 个父日志全部装入，无需缩减。
- plan / script / manifest SHA-256：`0568c50ee1835c3851bbc110fca3afe17c8897c991add85c6f8abd922befc76a` / `444e7421d2cfcda83d38c39bdbb9e7fb3552474f4d0b73ec20cb73f76797f282` / `8e11ecac3fea4688d8fea51b7d4ab553224c48a5beee495d8c4a66f4dbb54803`。
- verifier v2 exit 0，结果 SHA-256 `c04ed084f0698b0a142cdbb3323e80996a6882f282d84fae43e7fc58c0ffb22e`。
- static checker exit 0，结果 SHA-256 `7d9b2b570fdaf809bc7157ea6d243449325857ff201e61ac238d61b0d010abcb`。
- 两个校验器均按真实 driver v13 计算 cutoff 为 `2026-11-03T23:05:00+08:00`；25 条 worker/CUDA 空值链、latest ledger、NOT_STARTED、字典序和最长路径 `232 < 240` 均通过。
- 冻结规划量：grid `23,720`、provisional anchors `22,825`、164 个 DB 分片。
- `(shard+map)` 合计 `84,398,059,520 B`；六点中位比例外推物理读约 `114,408,984,347 B`，不是门槛或保证。
- read/rchar/output 硬上限合计 `138,085,150,720 / 664,555,012,096 / 5,399,117,824 B`。
- 规划活动时间 `5,968 s`；加每父日志最低 30 秒双采样和 60 秒冷却、无额外门禁等待时约 `8,218 s`。cutoff 会让未启动后缀保持 `NOT_STARTED`，不保证 25 个全部完成。

## 必须由用户确认的冲突

固定 driver v13 公式为：

`cutoff = min(true_start_deadline, true_next_mainline_action - 2880 s) - 300 s`

代入用户给定：

`min(23:10, 00:00 - 48 min) - 5 min = min(23:10, 23:12) - 5 min = 23:05`

因此 `23:10 / 00:00` 与“cutoff 23:07”不能同时成立，且门槛与公式均未获准更改。可选处理是：

1. 保持 `true_start_deadline=23:10`，接受实际 cutoff `23:05`；或
2. 若必须得到 cutoff `23:07`，将 `true_start_deadline` 改为 `23:12`（其他门槛不变）。

在用户明确决定前，不生成最终执行请求和全锁 init 草案，不交 Claude 作最终有限核对；已生成 bundle 与校验结果保留，不连接服务器、不初始化真实 policy。

