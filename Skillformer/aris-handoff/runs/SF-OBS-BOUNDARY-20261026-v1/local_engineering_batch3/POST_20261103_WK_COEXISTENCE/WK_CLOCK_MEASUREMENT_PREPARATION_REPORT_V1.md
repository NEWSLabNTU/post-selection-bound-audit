# WK 共存时钟测量本地准备报告 V1

状态：`LOCAL_PREPARED / AWAITING_USER_APPROVAL / NOT_INITIALIZED / NOT_EXECUTED`。

## 固定绑定

- 条目：`scaleout_clock_remeasure_wk1103a`
- gate v7：`57d838a058f8da9c1601be32721778433779ae7f7b595acd2e54e856451ebee7`
- runner v8：`38c2c671e3b41dfab2fed7f470a9422dd46ff1cea993cc72b3346c7ea894c93a`
- preparer v5：`c64e5bb8d8e8d08cb436d7452847838ef19e5bee71b04559e8c5a0a48251dd91`
- 固定请求 V4：`e122ee072afc9ca4f80b59a70690647756462289678e2baf5fdae945446aefe0`
- Claude 交付复审 PASS：`3625ab250bbfe4a1d07b1ab4bad3a4954b4e77bd166d9164cf0fcd2cd7a74123`
- WK 决定 JSON：`99db5d6fb2bbf26c7f5d482ce9937728fee22d8a83c684431a0d75225aa3ab7e`
- WK 回复原件及实例内逐字节副本：`37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`
- init JSON：`6222542ac5ae154898f861df66ca507c1b5af80c9d024535db73fbd489acbdb8`

## 待用户批准的唯一服务器动作

固定命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py' 'scaleout_clock_remeasure_wk1103a' 'clock-measure'
```

未来批准后才允许：先以 gate v7 在真实 policy 上全锁 init/open，只对上面这一条 runner 命令申请宿主网络权限；runner 返回或提权被拒后先 close，再读证据和登记结果。远端仅执行一次 `date`，不读取数据、不使用 GPU、不写 WK 的部署目录、写域、数据根或账本，不读取 WK 状态。

批准原文仍须明确：占用窗口 ID、hold 尚未释放并由用户担保、距除 WK 外的下一主线动作至少 20 分钟、VPN 已连接、本机保持唤醒；失败、断线或状态不明时不重试、不清理、不自动重连并保留 hold。WK 回复要求避开 B1 和获批的 WK 状态读取；用户现已明确 v0b02 收尾前不批准 WK 状态读取。

## v0b02 后续时间约束

新时钟测量 PASS 后才生成 v0b02 bundle。用户给定 `true_start_deadline=2026-11-03T19:50:00+08:00`、`true_next_mainline_action=2026-11-03T22:00:00+08:00`；按现行 driver 口径，计划 cutoff 为 `19:45`。`cutoff + 3000 s = 20:35`，已经是整 5 分钟，因此最小允许的 `policy_expires_at` 为 `2026-11-03T20:35:00+08:00`。

目标是在约 19:41 启动 v0b02 control-upload。若完成时钟测量、生成 bundle、校验和后无法在该目标窗口启动，则停止并报告，不自行放宽时间或沿用旧时钟。

## 本轮实际边界

本轮只运行本地 preparer；真实 `execution_policy.json` 未修改，条目未 init/open，未连接服务器，未读取真实数据或 GPU。当前真实 policy SHA 为 `7dc89d15e0e4546d70b353fc7f1c43d82abd93ed249a3fc9daa10c8b10eac3f4`。
