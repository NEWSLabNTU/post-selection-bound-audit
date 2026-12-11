# A4 codec-1 单任务批准草案

**DRAFT，待同包 upload PASS、Claude 复审与用户独立批准。** 条目 `a4_codec1_task_20261106_v1`，`task`，ATTEMPT1。只调用既有 v4 入口执行一次 codec-1，写入本线新根 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_codec1_task_20261106_v1`。输入只限已验收的 D0/V0 四份清单所绑定的数据。训练 seed 1、完整 400 epochs。H 和每臂 pilot 上限均为 19,200，正式 U 仍待定。

- [绑定的 task plan 草案](LAUNCH_BOUND_V1/G3_CODEC1_TASK_PLAN_V2_BOUND_DRAFT_V1.json)，SHA-256 `577a9c078b5300812450f3795b578a5ccaaf1c2799f1805ce6aa7ee668ae5835`。
- [独立批准模板](LAUNCH_BOUND_V1/CODEC1_TASK_APPROVAL_TEMPLATE_V1.json)，SHA-256 `264fbdc1a235456fbf7ffce106a3e459d1fcab6f0a0d98ad737651a59e25568e`。

只在两个真实角色 PASS 条目和相同 32 项静态包的 upload PASS 齐备时 open。实际批准须固定任务专用 policy 投影与最终 spec SHA。当前 spec 的 `per_task_user_execution_authorized=false`，投影 SHA 留空。上传包不包含授权投影。

任务批准须明确现场 GPU 空闲检查。v4 通过控制校验后、启动 worker 前调用原检查，要求恰好 1 个 GPU、0 个计算进程、显存使用严格小于 1024 MiB。忙则 exit 3，无轮询、重试或续跑。原训练 worker 的复查仍适用。真实设备绑定 `cuda:0`，用途为 A4 校准，产物仅在五项复用条件验收后才可提交正式复用。

| 限额 | 值 |
|---|---:|
| 内层任务 | 28,800 s |
| 产物 | 16,777,216 B |
| 回传 | 25,165,824 B |
| 本地硬上限 | 29,087 s，约 8.08 h |

按既有公式，回传余量 `R=96 s`，远端硬上限 28,956 s。用户批准有效期的剩余秒数必须严格大于 `29,087 + 330 + ceil(实测 RTT)`，静默窗口也至少覆盖这个和。RTT 合格上限为 10 s，对应至少 29,427 s，按整分钟填写至少 **491 分钟**。实际期限应留出准备时间，并按新的 clock offset 换算服务器截止。任务 policy 投影还必须满足远端授权有效期校验。R 的吞吐假设待实际 upload 核校。

实际批准模板须填写精确命令和各 pin、用户原文、独立复审、clock、VPN、唤醒、K 互斥、hold、静默窗口和另一主线运行状态。running=false 时五项共存字段全 null，running=true 时核通用证据。VPN 核验使用单独获批的无参数 `rasdial` 和 NEWSLAB442 证据。当前模板中这些字段仍未确认。

获批后全锁 init，核 VPN 后 open，只对准确的 runner v2 命令单独申请 `require_escalated`，运行一次。runner 返回后先 close，再验收 checkpoint、provenance、completion、双侧时间与 SHA，最后 record-result。超时按原规则 fail-closed，保留现场和 hold。完整 400 epochs 未完成时，**复用条件 1 不成立**，部分产物不晋升。忙、失败、超时或状态未知均无自动重试、清理或重连。
