# A4 第二阶段本地交付复审请求

请 Claude 复审 raw 和 output_only 的本地草案、固定前驱、真实入口走查和资源测算。草案已生成，两臂的真实启动均受现有产物上限阻塞。请在回复里写明审查者、模型家族、会话是否 fresh、结论以及 blocking / non-blocking 项。

派发 SHA-256 为 `ddd872d45cd92301fc04e35c7cb518b56d817be685bb996d3ca9908d8565f97b`。本地 RTX 4050 测量由用户单独批准，使用合成输入执行一次。

## 草案和固定前驱

- `DRAFTS_V1/phase_plan.json` 按 G1 native 阶段结构固定 raw → output_only。沿用实际 codec 阶段的四个最终清单 SHA、K 冻结记录、U 选择规则和预注册 SHA。两臂均为 full q、seed 1001、lr 3e-4，分别使用 `raw_waypoint` 和 `output_only_frozen_D`，均跑 19,200 次更新，每 960 步做一次完整 V0 验证。H 仍为试运行上限，U 尚未冻结。
- `DRAFTS_V1/upload_plan.json` 使用独立根 `a4_native_bundle_20261106_v1`。`bundle_diff.json` 逐项核对 codec v6 的 31 个文件，30 项路径和 SHA 完全相同，唯一替换的是 `phase_plan.json`。两臂共享这份静态包，任务专用 request、spec、policy 投影随各自 task 发送。上传草案继承 120 s 和 2 MiB 回传上限，仍为 DRAFT。
- `DRAFTS_V1/raw/` 与 `DRAFTS_V1/output_only/` 各含 task plan、spec、request、未授权投影。两者各用独立任务根，output_only 的 `raw_task_entry` 指向 `a4_raw_task_20261106_v1`，门禁要求 raw 在同一 native plan 下 PASS。两臂引用同一已验收 codec；raw 的模型走 waypoint，output_only 的模型使用冻结 decoder。
- 两臂阶段草案的 `seconds`、`output_bytes`、`gpu_memory_cap_mib` 均为 `null`，任务回传上限也留空。无任务授权、可执行 plan 或真实 policy 新条目。已验收 codec 的复用条件 1、2、3、5 为 PASS，条件 4 留待正式协议核对。

| codec-1 前驱 | SHA-256 | 远端归属 |
|---|---|---|
| 实际阶段 plan | `831ff9474d418c16bd1ad9087477dba4cdf2ad2138c608d67c5118fcab3a320d` | codec v6 bundle 根下 `phase_plan.json` |
| producer request | `5c9fe18c76f8f820bab9cb045de96f2346c379e61f722f5a4cfa30a9b7cb0216` | codec task v4 根下 `training_request.json` |
| checkpoint | `6a315eaf34dd951f0a3efe08f3eb405ab3ca7edcd821645aba46965656157ae4` | codec task v4 的 `training/checkpoint.pt` |
| provenance | `972446cbc17729f6187cbca5e76e32ab53129cbe39b001b70586d758ae9a054d` | codec task v4 的 `training/provenance.json` |
| completion | `82bd16a0aba46fbec1d28da1549634274fd7ee91f367f167241b4bcc933909d6` | codec task v4 的 `training/completion.json` |

阶段 plan 的 SHA 同时见实际 upload plan 和已执行 task 的 bundle pin。验收回复为 Claude Opus 5.5（Anthropic，cross-family，非 fresh），SHA-256 为 `ce3ba71ce52f5f27ea542a2da470d3844434c3390470d7fee9585d2b5de924ae`。

## 资源证据和建议

### 显存

| 臂 | 总参数 / 可训练参数 | FP32 参数 | FP32 梯度 | AdamW 两组 FP32 矩 |
|---|---:|---:|---:|---:|
| raw | 7,630,748 / 7,630,748 | 30,522,992 B | 30,522,992 B | 61,045,984 B |
| output_only | 7,670,196 / 7,617,384 | 30,680,784 B | 30,469,536 B | 60,939,072 B |

单份主干激活 `[32,20,81,256]` 为 50.625 MiB，单份 FFN 中间张量 `[32,20,81,512]` 为 101.25 MiB。注意力分数或同形浮点掩码若完整物化，单个空间块约 32.04 MiB，单个时间块约 7.91 MiB。主干有三个空间块、三个时间块，反传还保留多个投影、残差、归一化、dropout 及其他中间量，另有图编码、解码器、优化器临时张量和分配器余量。这些是单张量量级，实际并发占用以测量为依据。

`measure_native_resources_v1.py` 通过本机 WSL 的 PyTorch 2.7.1+cu128 执行一次，设备为 NVIDIA GeForce RTX 4050 Laptop GPU。输入是 batch 32 的合成 20 agent、60 lane、20 时间步 FP32 张量，所有位置有效，output_only 使用随机初始化并冻结的同构 codec。每臂做七个 AdamW 更新和七次 no-grad 验证前向，各自前两次作预热。包含 CPU 合成批次打包、传输、前后向、梯度裁剪和调度，逐步同步计时。设备和运行区间记录于 `test-evidence/RTX4050_ONE_SHOT_V1.json`，SHA-256 `2a0a97b45341d98474f8fe28c31b560e691db8d78ec1b65fa3571be00f733913`。

| 臂 | 峰值 allocated | 峰值 reserved | 训练均值（后五步） | 验证均值（后五步） |
|---|---:|---:|---:|---:|
| raw | 5,833,416,704 B / 5,563.18 MiB | 6,350,176,256 B / 6,056 MiB | 676.254 ms | 155.524 ms |
| output_only | 5,832,825,856 B / 5,562.62 MiB | 6,364,856,320 B / 6,070 MiB | 651.952 ms | 158.924 ms |

建议两臂各设 **8,192 MiB cap**。相对较大实测 reserved 峰值留 2,122 MiB（约 35%）；共卡规则因此要求启动和 post-load 两次观察的空闲显存均至少 **10,240 MiB**。本机硬件、内核选择、分配器和输入分布与共享服务器有差异，短测未覆盖正式 FLOPs 计量或完整验证周期。

### 时限

20 次 V0 各有 `ceil(78,437/32) = 2,452` 个 batch，总计 49,040 个。按 `19,200 × 实测训练均值 + 49,040 × 实测验证均值`，raw 约 20,611 s（5.73 h），output_only 约 20,311 s（5.64 h）。末批五条仍按满批时间估算。codec-1 的约 26 ms/步包含摊销后的验证，仅作已执行任务的参照。

建议两臂各设 **36,000 s（10 h）**，相对较慢本机估值留约 15,389 s 给真实数据加载和校验、首次 FLOPs 计量、保存以及共卡波动。短测没有覆盖完整任务，时限是执行上限而非完成保证。

### 产物和回传

CPU 上用真实模型定义和同样的 `torch.save(state_dict)` 格式在内存中测得合成 checkpoint 为 raw 30,610,211 B、output_only 30,774,523 B。codec-1 已验收 provenance 为 9,371,676 B，其中两份 `record_ids` 按同一 JSON 格式单独编码为 9,330,904 B。仅 checkpoint 加相同 record IDs 已分别约 **39.94 MB / 40.11 MB**，native provenance 还要保存 19,200 条逐步日志、20 条验证、FLOPs 计量和其他元数据。短测不生成正式训练产物。

建议经独立复审后采用 **44 MiB output（46,137,344 B）和 60 MiB return（62,914,560 B）**。44 MiB 的 base64 载荷约 58.67 MiB，60 MiB 留约 1.33 MiB 给封套、分段填充和元数据。现有 v4 common 的编译上限只有 **32 MiB output**，回传编译上限为 64 MiB。即使只计算未序列化的 FP32 张量加 record IDs 也超过 32 MiB。真实 gate 在 policy 副本上拒绝了 44 MiB，exit 2，`task output cap differs`。因此现有链没有可用的 native output 限额，正式定稿前需要另行批准并复审传输上限的适配。

## 真实入口走查与另一项运行风险

- 测试在 policy 副本上依次使用真实 gate v4 和 runner v4 完成 upload → raw → output_only，每个动作一次，唯一替换为 SSH `Popen`。静态包的 31 个 SHA、三份 task 文件的 SHA、远端根和前驱根均在真实 payload 边界核对。raw 的合成结果经 gate close 和 record-result 登记成副本 PASS 后，output_only 通过 raw 前驱门禁。回传工件是合成封套，无真实任务、训练或 GPU 启动。该测试使用独立的正数限额 fixture，验证结果不依赖填入草案的用户限额。
- 两臂分别以真实 codec 产物和原 producer request 走真实 v6 `--preflight-only`，exit 0、`arrays_read=false`、`gpu_used=false`。每臂各有三次单文件篡改故障注入，checkpoint、completion、producer request 均在真实入口以 exit 2 拒绝。路径本地化时保留真实文件的原始字节、SHA 与生产者的原远端 request 内容。
- 本机测量输出了 PyTorch nested-tensor `UserWarning`。当前 `a4_action_remote_v4.check_task_child` 在 child exit 0 时仍拒绝非空 stderr，已用该警告类型的合成 stderr 在原函数复现拒绝。服务器是否产生同一警告尚未验证。请核对它对 native 验收的影响，再决定是否需要单独的传输修订。
- 完整走查索引为 `test-evidence/NATIVE_WALKTHROUGH_1793961068753640100/SUMMARY.json`，SHA-256 `dd0609dfd99f86c5a2f0d4293c2089c52443d4af0cdea6f2462fc7525c163c88`。固定 gate 把副本的 attempt 记录写到其自身 `test-evidence/NAT_1793961068753640100`，索引逐项链接。较早的本地测试记录保留，当前验收引用本节索引。

## 复审核对项

1. 核对真实 codec 前驱的绑定、31 项包差异、两个 task 根和 raw → output_only 的依赖，以及四个清单、K、H 和 U 规则的继承。
2. 核对真实 gate/runner 只替换 SSH `Popen`，核对 v6 正例和六个篡改拒绝。
3. 核对显存、时限和产物推算，区分本机测量与共享服务器预算。重点核对 32 MiB 产物阻塞和 stderr 风险；请将任何执行链变更列为另行决定事项。

服务器连接、服务器 GPU 查询、真实数组读取和真实任务启动均为零。真实 policy、预注册与合同 SHA 核对无变化，`read2-final-20261105-hold` 仍有效。
