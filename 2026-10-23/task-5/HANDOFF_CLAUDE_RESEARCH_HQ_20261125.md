# Claude 恢复后的科研统筹交接 · 2026-11-25（台北）
Tier 1 - 接错运行身份会重复工作；以现场原件和对应裁定恢复。[C01][C03]
Action: none

## 恢复时先看这里

**M_X v3 正式启动项已关闭。** 11 月 25 日 04:08:34，241 的生产 watcher 记录启动脚本成功；04:16:10，已在物理 GPU1 确认第 61 步。本件用该时点界定“已观察”。Claude 恢复当天的最新步数、终态、逐轮比对和 M_Y 状态，须向原执行线取同一实例的最新回执。旧交接中的“等待 SSH”“等待 v2 完训”和生产 HOLD 已先后被现场裁定取代。[C01][C02][C03][C04][C14][C15]

工作根为 D:/Codex/2026-10-23/task-5。先核本件和相邻 CLAIMS_HANDOFF_CLAUDE_RESEARCH_HQ_20261125.txt 的摘要与末行，再读 cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md、环境表与 research-core 更新稿。11 月 24 日原件和补充 01 仍是历史凭据；补充 01 引用了原件的确切字节，因此本次另存接续版。交接中的文件号可在文末查相对路径。对保护资料和一次性任务，只打开派发点名的文件，列名也受范围约束。Claude 的技能卡与 Codex 更新稿是否同步，恢复时按摘要核实。[C01][C02][C19][C20]

## 为什么保留 v2，又启动 v3

v2 在 11 月 24 日 22:02:09 完成，自报 100 个 epoch，最终步数 413700，终态双字段为 completed_finished / finished，原 job、entry 已退出。它保留作审计与 v3 的逐轮对照，不进入评分。终态证明作业结束，100 个 checkpoint 的逐项等价性仍需比较。[C05][C07][C21]

暴露实验需要区分训练暴露条件与起始模型差异。v3 和后续 M_Y 在实际训练入口记录初态与首个前向，两个臂最终按登记判据互比。CPU 重建只能提供辅助对照：与重建比用参数字节摘要判定，同值张量的归档文件布局可不同；两个臂由同一代码写出的状态文件仍须检查。初始身份、随机状态、检查触发与首次前向的时序按 CL613 原裁定。当前可写入方法的是“如何测量”；截至本交接，尚无暴露效应方向、效应量或留出泛化结论。[C05][C07][C21]

## 工程修补及其现场证据

| 阶段 | 故障、做法与可复用证据 |
|---|---|
| 正式候选 v5r3 | 修了 smoke 启动后回执写失败的清理，以及卡门对总线和显存读数的核验。限定清理身份、entry 优先停止，并保留正常、超峰值和超时分支。原 13 案回归、现场错卡负例与一次 Claude API 复审收在交付里。r2 的安装器与包装器是历史件；最后一次正式安装使用只接受指定 v5r3 字节的包装器。[C06][C14] |
| 原生 loader | 首次探针清环境漏了正式 PYTHONPATH，错走指向缺失 /mnt/disk1 的 editable finder。续测恢复原入口绑定和正常 site 启动，MetaDrive、ScenarioNet 从 /mnt/evo 加载。241 上真实 UniTraj/Lightning loader 的四个 worker 各读 128 条合成 H5，合计 512，退出码均为 0。CPU 证据关闭了装载问题，CUDA 前向另在现场测量。[C08][C03] |
| 隔离、断线、退出 | 共享 241 用现场资源门槛，宿主物理 GPU1 至少空闲 16384 MiB；45 分钟是单次预算，含退出余量。未知 session 单列 UNKNOWN，并阻塞后置卡门。CPU 断线后验证受控停止和独立读回。#2870 对 /proc 的断言证据不足，保留 UNKNOWN；#2874 以实际目录 FD 对应的挂载 ID 核实隔离及退出。#2879 静态落位成功；#2884 活体准备失败，#2885 查明外层只读 /proc 阻止嵌套用户空间写 uid_map，消费标志尚未创建。之后负责人取消修补次数上限、委托统筹跟进至正式启动；每次实锁和发令仍分别绑定。[C09][C10][C11][C12] |
| 新影子根与设备 | R2 的 handoff 客户端返回成功，但 #2897 直接读回确认没有消费标志，私有视图查不到现场 UID 对应账户。新根补限域账户解析。#2900 查明私有视图只暴露物理 GPU1，内部 NVML 序号变为 0。两侧分别验索引，以同一 BDF、UUID 和实际 entry 进程相连。R6 同时校正观察器摘要，前序受控退出后才启用新根。生产脚本仍按宿主索引 1 选卡。[C11][C12][C22][C23][C04] |
| 合成 GPU 演练 | 原 v5r3 模型配置、种子 20261007、学习率 0.00075、batch 128、四 worker；512 条纯合成素材。作业参数的 4 GiB 配额与现场行动预算、写入上限是不同约束。R6 的实锁 #2911、watcher 出生和令牌 #2913 分别签认，#2914 发令。自动观察期望 run_record.json 含 run_id，实际见 RUN_LINEAGE.jsonl。用已签观察器在同一活体 entry 补证，#2920 的 46 项均匹配；#2922 独立确认 436 个登记进程身份已退出、无本次 GPU 残留。保留自动观察失败原因，第三方复核可从启动报告 C07–C10 回到原件。[C03][C12][C13][C14] |
| 正式部署 | #2923 核实新目录与现场资源，#2924 再核 v2 终态。#2926 安装 v5r3，六份摘要与 dry run 通过；#2927 核实 watcher 出生、等待状态与准确令牌。单签 mx 后 #2929 持久化该行。#2936/#2937 同一原生 run a93dde243a8a4fddbdc3ff9f5bb9387b、job 4027908、entry 4028019，GPU1 总线 00000000:04:00.0；epoch 1、step 0 完成首次前向。04:15:28 至 04:16:10 步数 3 → 61。同窗无告警。M_Y 尚未发令。poll4 盯 watch4，正式 v3 启动用 watch5 独立读回。[C03][C04][C14][C15] |

## 主线状态与工作顺序

以下是恢复建议。云端[假设与推理台账](https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit)解释假设、替代解释和证据强度；[设计与规则索引](https://docs.google.com/document/d/1uQWkVkE57HdsivvotU6FUyIr_w2QH1W5Qsh8a_KVUHM/edit)定位权威版本与登记；[进度日志](https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit)第 131–132 节记载 CL620/621/622 与结果表设计的先后。三份云端记录均早于这次正式启动，运行事实以原执行回执为准。[C01][C03][C16]

1. **先保护已有运行，同时推进本地工作。** CL417 从 watch5 取同一实例的后续状态，随 checkpoint 到达，按原规则逐 epoch 比 v3/v2 的身份、步数、暴露、lineage 与允许字段。遇缺项记 INCOMPLETE 并只读复查；禁止差异按原裁定停后续。CL286 由原会话 01a1f36e-a5a2-7350-bebc-94cd46eba177 持有 truth_run_01。最后已核 A1–A3、A3 已应答，下一节点 B1；会话估计 11 月 26 日晚至 27 日晚完成本轮合成 N 演练与报告，仅供排期。恢复时核最近回执。Wayformer 由原会话继续，用户此前估计周末结束，本次无新现场读数。[C02][C03][C05][C21]
2. **WOMD 是当前可并行推进的主线。** CL308 第二波由 CL641 结案。种子 08 的 R/V 由封存回执绑定；读者实现改变此绑定时再审。CL436 的 r3 空白表已接收，90 项属于设计验收；两次越界已留档，后一次正文检索接触范围未知。先向 CL298 原线核 dev32 DONE 和报告 12 的实际交付；再按 CL620/621 与 g01 r3 对最终候选核两波绑定、公开字段、运行身份及登记量 145。145 要分全体重抽框、可替换场景支持与排除数，遮蔽条件按可替换数判；既有候选按全体数判，差异必须在正式访问前关闭。表注、分母和区间定义可先写；合并 N6−M1 的 A95/A98 用 225/228，M2−C-eval 用 222/229。正式访问、解盲和填结果各按原授权。[C01][C16][C17]
3. **论文与模型选择同步准备。** 先写方法、估计量、比较对象和表注。CL638 两家可行性材料已有，CL642 已恢复 Fable 报告。定第三模型前，查候选 checkpoint 的训练集、许可和输入协议，特别是 NDPNet 的 WOMD 训练来源；在 AutoBot 留出揭盲前锁定选择及新策略。跨领域已有修正事后最优的先例，论文写清运动预测里的具体对照与边界。等待各线实测后再写比较结果与阶段综合。[C01][C18]
4. **最后处理真正串行的节点。** v3 双终态、1–100 epoch 完整性及 v3/v2 比对通过后，复核 M_Y 自身的 smoke、实际 entry 停止与超限/超时处置，再单独裁定 M_Y。两臂首批后比较实测初始化。任何留出读取依原登记顺序。运维工作按事件插入，已关闭的 CPU 和 R6 演练可直接引用。[C03][C05][C06][C21]

**以后怎样减少返工。** 首次派发就写明服务端实际入口、产出字段的文件、观察它的进程和路径、一次性标志的消费点、回执丢失如何判明，以及满足门槛后谁能直接继续。执行方一次提交可验的现场前提与正反例；常规工程修复在授权范围内解决。改变登记口径、身份/尝试或保护数据边界才交统筹裁定。CL436 的历史越界说明第一条命令的作用域也必须写清。[C03][C16][C20]

本件供恢复上下文和排期。此次未改云端台账或索引，未连接 241，未派发、未读保护资料。尚待恢复时核对的事实为训练最新进度、CL286 后续回执、CL298 报告 12 与 Wayformer 实际终态。

```claims
C01 | sha | HANDOFF_CLAUDE_RESEARCH_HQ_20261124.md | df7a93b41efe162d7c0023ead70d53b49d3f2ad9c85a0f870a801e38367d2597
C02 | sha | HANDOFF_CLAUDE_RESEARCH_HQ_20261124_ADDENDUM_01.md | 2069ca2f55963cbb99e56f256839bbab82feb91134a6dc72deddaa9daf4d17c3
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/REPORT_CL417_FORMAL_MX_V3_STARTED.md | 728235756f80b32db75356b2644144a650d15315a9c6e7225e66dffcd5823948
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/FORMAL_MX_V3_START_VERIFIED.json | a1da9bc77dd902c71fabf93115587588fae30e204a3ce86b94ba62bb7cad6a14
C05 | sha | cl613_cl417_cl612_gate/ANSWERS_CL417_CL612_QUESTIONS.md | fc597048b839c16d1ccb8fdc8302ddede81317a59a4f5c2cf669e92436936a6d
C06 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/DELIVERY_CL417_WATCHER_v5r3.md | 22213049b0f9dfc12d9ca3b1d6ebf4b2c8512def6a84841e628bbdf63dd44d1e
C07 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/REPORT_CL417_V2_TERMINAL_READONLY_r2.md | 2bbbe3efbc93ba039d233e1f34c019efa6d1999ff9f07ab8179863bf29f13a94
C08 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/REPORT_CL417_241_NATIVE_CPU_RETEST_R2.md | be6eb425a8ed272e6496ae4df84e3acb1191218159b4de003025a9f219122737
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/REPORT_CPU_REPAIR_1_AND_GPU_DECISION_2874.md | fd1204d3f15350ff39716f7180586ecf45435c252f279a03c61835c91e087c78
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/REPORT_CL417_STATIC_2879_AND_LIVE_CPU_SIGNOFF.md | a750b26cb63b8cb89cf1da01ebbbe0deb812f6e16ff970c098f011b34191cccd
C11 | sha | GATE_CL417_LIVE_CPU_R6.md | 404327a7f65c464df58510e5d973e73cf16867e8b3fcdc1b11cf74946ed8e5ef
C12 | sha | GATE_CL417_AB_GPU_HANDOFF_2911.md | d38c91603634f04a965a62097453562f9232594cd3144069fa9b2c2bb9484048
C13 | sha | GATE_CL417_AB_WATCHER_RELEASE_2913.md | b412fabc63d134be33897ba086c786a5e57f75b1edcd52e2e2635608339d4a5a
C14 | sha | GATE_CL417_INSTALL_V5R3_AFTER_2922.md | f1e76e8cf9e5919ae9d432f15583004cd1f3fd48da4f0a9bb94b393035cca1fa
C15 | sha | GATE_CL417_RELEASE_PRODUCTION_MX_2927_R2.md | 463b6973a44a9a571d5f43823a3584164eb71eb4208f092064e0f3f35fc3d39c
C16 | sha | GATE_CL436_TABLE_DESIGN_R3.md | 2638a75e2eccd7205e7ff556770deee5ee11f91d9744339a3a41a071c91123ac
C17 | sha | cl641_cl308_wave2_final_gate/GATE_CL308_WAVE2_FINAL_AND_SEED08.md | 10df092afd6ad60fd9ee7bd6d2784a70ac0c76d0d985d9b045d325c3a235ac01
C18 | sha | cl642_cl638_fable_r2_recovery/FACTS_CL638_ADDENDUM_FABLE_r2.md | f08b3b11b08d4947b528eaf237f7560c1fb332f6b858115d57967da3a4f2d26f
C19 | sha | cl635_skills_release_active/ENVIRONMENT.md | 436ba76f569da16f8abee9f131e26aa4ca2516977e27e06d9ab05dad26da9d5f
C20 | sha | cl436_research_core_revision/research-core/SKILL.md | bc0b400e805ef1bbf6b2e87fdadcbfe3b7f28d910077d458ef36b03e0b9312fd
C21 | sha | cl613_cl417_cl612_gate/RELEASE_DRAFT_CL417_v3_MY_20261124.md | f2783af06c31d3240bdb5f2c380f97df469a054eda97808e2e49d0bc5b1a2be9
C22 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2897_10.4.42.241/stdout.txt | 062aabb4a39134ce6b3713a2fc7bd3994542cfafa18ef2bbbfc07d93a6cf5c9d
C23 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2900_10.4.42.241/stdout.txt | 403471154c36e21f92a5a819eb34998483a8a4b5dc3846e6f0d5ab97edb603e4
```
