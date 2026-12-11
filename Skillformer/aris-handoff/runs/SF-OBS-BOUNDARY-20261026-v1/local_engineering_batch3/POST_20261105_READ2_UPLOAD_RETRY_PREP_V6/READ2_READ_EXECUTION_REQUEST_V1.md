# 读取二动作二 read 执行请求 V1

合同：`SF-OBS-BOUNDARY-20261026-v1`。

状态：`UPLOAD_PASS / READ_LOCALLY_PREPARED / READ_NOT_AUTHORIZED`。

本文件不授权服务器连接、真实数据读取或 policy 写入。动作二属于真实工程回执/排除文件读取，必须由用户单独批准；动作一的直接启动授权不扩展到本动作。

## 1. 前置状态

- 同一 remote root 的 upload 条目 `k_read2_fv2bu` 已正式登记 `PASS`，attempts=`1`。
- upload runner summary SHA-256：`2e2538c9ffab24b30ff628e015cad0266372806f6f27ef84bd9ef70bc96e0d72`。
- upload 工程报告 SHA-256：`b6227b4f5f190e02e72fa09a098d4a847436c7ed85b287c5cbbadd49a941c078`。
- 当前真实 policy SHA-256：`9817539362d9d2713c7d98196f68910bd75df19ea76f14756e045ce681269a64`；全部动作授权开关关闭，`execution_forbidden=true`。
- `read2-final-20261105-hold` 仍为 active、未释放。

## 2. 固定输入与复审

- read entry：`k_read2_fv2br`。
- remote root：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261105_full_v2_retry2`。
- read plan SHA-256：`87287a8177431394988ec85d727d2169b6fe966b879be214f36d8e0cc68bd68b`。
- worker spec SHA-256：`6537e2f9fbc38e0b48541328f968ff0db42a18de9d0bba3fe48dbda8eacedcb0`。
- reader 硬上限：`1,800 s`；report cap：`134,217,728 B`；wire cap：`188,743,680 B`。不放宽。
- 完整 catalog SHA-256：`4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154`；D0/V0/A=`174/133/45`，共352父日志。
- 精确 catalog/tool-chain fresh Opus 5.5 cross-family review：`PASS`、0 blocking，回复 SHA-256 `b25833636f796878089eb7a94bc7b8540d8ab0cd85bb83170e81c80a661f07be`。
- retry2机械差异 fresh Codex limited review：`PASS`、0 blocking，回复 SHA-256 `6fa503b276e685a480e7ab2331898a301495a34aebea685bb3238ccc1c055aa3`；身份为OpenAI / Codex GPT-6 family / fresh / same-family provisional。它不替代上述cross-family复审。

## 3. 读取边界

read只按固定白名单读取：

- D0/V0 的身份数组和排除文件；
- A 的排除文件；
- 读取一已保存且固定SHA的D2 JSON。

禁止：重开DB、读取地图、B、feature/target/pose/agent数组、`data/h5`、`runtime`、另一主线路径、GPU。不得运行loader或模型。

即使比较结果为MATCH，终态也只能是 `COMPARISON_REQUIRES_USER`；用户解释和明确决定前不得冻结K、启动A4或训练。

## 4. 最终批准时必须重新确认

- occupancy window仍为`read2-final-20261105-hold`，由用户担保且未释放；
- VPN已连接，本机保持唤醒；
- 另一主线没有服务器动作，下一次preflight/launch至少在66分钟以后（建议180分钟）；
- `running=false`，五项共存字段全部为null；
- D0（含历史首个）、全部V0、当前已接受的45个A均可用于本次catalog枚举；
- K主线mutex已释放；
- 固定时钟记录仍在24小时有效期内，并且local/server expiry仍留有完整执行与验收余量。

任一事实变化或授权窗口不足，禁止open。

## 5. 精确 runner 命令

仅下面这一条命令可以申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261103_K_READ2_EXEC_PREP_V1\k_read2_runner_v1.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261105_READ2_UPLOAD_RETRY_PREP_V6\READ2_FULL_BUNDLE_RETRY2\read_plan.json' --plan-sha256 87287a8177431394988ec85d727d2169b6fe966b879be214f36d8e0cc68bd68b
```

流程：固定SHA和upload PASS核对 → 全锁init `k_read2_fv2br` → 宿主VPN检查 → open → runner唯一一次 → runner返回或提权被拒后先close → 再读证据 → 完整本地比较 → record-result。

## 6. 停止条件

任何SHA/policy不符、upload绑定不符、VPN不可用、门禁超限、超时、SSH断线、非零退出、远端envelope无效、报告超限、比较证据不完整或状态不明，均立即停止并保留hold；不重试、不清理、不自动重连、不放宽门槛。

本动作仍不是正式训练，也不授权K冻结、A4、GPU或训练。
