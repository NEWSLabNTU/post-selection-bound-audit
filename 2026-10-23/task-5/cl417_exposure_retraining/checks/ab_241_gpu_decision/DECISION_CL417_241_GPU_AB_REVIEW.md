# CL417 241 GPU A/B 单次影子演练决策包
Tier 1 - 本文件只供负责人裁定。启动会消耗一次 GPU 尝试，另行批准。
Action: none

**建议暂缓批准这一次 GPU A/B 启动。** 241 的候选导入、合成 H5 和四 worker CPU 验收已关闭。现有证据仍缺独占进程收容与可核退出、影子应用及独立签署依据、候选设备可见性与判定器的一致绑定。已完成的模型规格 H5、原件指纹清单和一次只读现场核查随包提交。[C01][C03][C05][C11][C12][C13][C14][C17]

## 第 0 步

按精确路径核对派发、回执与 v4 纪律。派发 SHA 与收到值及回执一致，回执末行为 `RESULT: PASS`。四项前提的 SHA 全部复算。SSH 2845 的原生 CPU 记录支持关闭候选依赖、合成读取和四 worker，四个命名空间有观测，独立 cgroup 当时无证。两个入口子模块的首次现场 SHA 与两包完整仓库历史的证据边界沿用原回报。新查到的前置缺件影响 GPU 裁定。[C01][C02][C03][C04][C05][C06][C11][C12][C13]

## 1. 合成输入与模型首批

SSH 2847 定向取回候选的 `AutoBotEgo` 和 `BaseModel` 两份绑定源码，远端、传输字节与候选 SHA 一致。配合既有真实 `BaseDataset`、候选 YAML 和已验收 CPU 输入逐项读码。原 CPU 样本可通过 loader，但首批模型链的未来预测与损失要求 60 步，原有两步未来值无法与预测对齐。原样本也缺 `BaseModel.log_info` 训练分支访问的 `dataset_name`。已在本机生成一份新规格纯合成 H5，逐样本回读字段、形状、类型和值。原 CPU 测试结果保留。本轮只生成及回读 H5 序列化，无 loader、模型或 WSL 重跑。[C03][C05][C12][C13][C14][C15][C16][C17]

| 字段 | 原 CPU 证据 | 模型规格本地夹具及依据 |
|---|---|---|
| `obj_trajs` / `obj_trajs_mask` | 每样本 `[2,4,29]` / `[2,4]` | `float32[15,21,39]` / `bool[15,21]`。候选 21 步位置编码、15 个 agent 槽，原预处理拼接宽度为历史步数加 18；模型使用 XY 和存在 mask。[C14][C15][C16][C17] |
| `track_index_to_predict` | 整数标量 | `int64` 标量 0，指向有效 ego，满足 `torch.gather`。保留第二个有效 agent，未用槽位 mask 为假。[C14][C16][C17] |
| `map_polylines` / `map_polylines_mask` | `[2,3,7]` / `[2,3]` | `float32[256,20,29]` / `bool[256,20]`，采用原非手动切分路径的 256 路段、20 点、6 坐标/方向 + 3 前一位置 + 20 类型槽；至少一条有效路段，编码输入为 XY 和 mask。[C14][C15][C16][C17] |
| `center_gt_trajs` / `center_gt_trajs_mask` / `center_gt_final_valid_idx` | `[2,4]` / `[2]` / 整数 1 | `float32[60,4]` / `bool[60]` / `float32` 标量 59，轨迹监督取 XY，ADE 分母有有效点，FDE 索引在有效范围，日志将索引转为 int64。值均为合成。[C14][C15][C16][C17] |
| `dataset_name` / `center_objects_type` / `scenario_id` | 没有 `dataset_name`，已有类型、场景 ID | 固定非空纯合成 `dataset_name`（S32），供训练日志聚合。类型标量 int64 供原 collate 转 NumPy，场景 ID 为唯一合成 S24。原缓存读法把固定宽度字节转字符串。[C14][C15][C16][C17] |
| batch、索引和清单 | 512 条、batch 128、4 worker、种子 20261007 | 同数量与 seed，维持不 shuffle batch 和不丢尾批。新 H5 为 12,311,325 字节，已生成无路径键表与无签署成员行。尚需为获审影子根重建 source/arm POSIX 索引、链接、mtime 和冻结根记录，重算实际摘要并核独立签署依据。[C05][C06][C07][C12][C16][C17] |

## 2. 已具备文件与动态缺件

逐件路径、大小和 SHA 见 `DECISION_INVENTORY.json`。21 项本地实件包括已接受的影子入口、`shared_common`、序列、watcher/start、部署核验器、两个配置 YAML、非执行影子配置、观察器、现场关联合同与离线判定器、pending site lock、本次合成件及两份原模型源码。另对照共享代码表逐字节验证候选 v5r3 start 内嵌的 14 个程序。原始签署文件及生产授权没有打开或复制。[C07][C12][C14][C16][C17][C18][C19][C20][C21]

| 前置缺件 | 责任方与最小决定 |
|---|---|
| 影子应用和独立签署依据 | 统筹指定有权为纯合成影子包签署的来源及载体，签署者提供一份按原 schema 逐字段匹配单一影子身份和申请额度的正式影子应用、独立的影子接受/等价依据。两者须绑定该影子根、合成数据摘要、范围及有效授权。现有 unsigned H5 与键清单可提供待审基础。[C01][C07][C08][C16][C17][C22] |
| 进程隔离与退出凭证 | 241 环境维护方给出本账户独占、可核子的委托 cgroup 或经统筹接受的等效收容与退出入口。说明外部观察者如何从宿主核 PID/NSpid、GPU PID 与同 UID 后代、如何在 SSH 断开后读回，并绑定有权限的无歧义定向停止机制与字节。实际使用前，须有不占 GPU 的退出证据。[C01][C07][C12][C13][C20][C22] |
| 设备绑定及判定器 | 统筹确认沿用候选 `CUDA_VISIBLE_DEVICES=1`，复审现有 `check_shared.py` 与候选的差异。现版本要求 entry 可见性字符串等于 UUID；候选按索引选择。可审的最小修订是保留候选索引，并要求同一 entry 的 `gpu_bus_checked` 明确显示逻辑 0 对应绑定 BDF、同次观测 BDF/UUID 唯一匹配、宿主 NSpid 在 NVML 表唯一落在该 UUID、首批状态仅 `cuda:0`。任一证据缺失判 UNKNOWN，单改 BDF/UUID/PID 起点应失败。现有判定器及候选字节保留，完整原生 A/B 采证到判定的接合仍待审。[C07][C18][C19][C20][C22] |
| 待最终身份生成的动态件 | 执行方在以上决定后绑定新影子身份及隔离根，再生成 POSIX 两份索引、链接、冻结根和成员、已审影子应用、job/payload、由真实 job 生成的配置、部署清单、合成前序双字段终态与实际已退出 PID、单条 watcher SHA 表和只供影子的 release。负责人最终只批准经核的 site lock SHA 与单次 approval SHA。当前无这些有效摘要。[C01][C07][C08][C17][C20][C22] |

## 3. 隔离现状、失联与退出

SSH 2847 在 241 原账户下只读检查。当前 `user-1000090.slice` 和 SSH 的 `session-30009.scope` 及各自 `cgroup.procs`、`cgroup.subtree_control` 均属 root，UID 1000090 对这六条路径无写权限。候选 Python 缺少 `os.pidfd_open`。这两项分别说明当前观察到的 cgroup 与候选进程 API 无法提供待审能力，其他委托域或内核能力仍待维护方给出证据。上次 CPU 已观察的 user/PID/mount/net 命名空间可用于设计，分离 job 和后代的持久收容、私有挂载的生产隔绝、宿主视角的 GPU/PID 可映射性、断线后的信号权限仍需在批准前绑定。现场影子父目录 `/home/thsxw/cl417_exposure/ab_shadow` 返回 ENOENT。[C01][C03][C05][C07][C11][C12][C13][C22]

正常退出走原受控停止文件和 epoch checkpoint 后的边界，保存停止接收、终态和退出回执。wrapper 的超时只约束前台序列，`nohup setsid` 的 job 及 worker 要靠已批准的收容与观察机制核尽。SSH 中断后，以独立尝试账、boot ID、UID、PID/NSpid、start ticks、argv、PGID/SID、cgroup、job.pid、事件与终态认领一次；比对本次 cgroup 任务和 GPU 物理 UUID 的计算进程表。只有身份和权限均确证后，才使用批准的定向机制处置本次仍存活者。连接丢失、退出留量后仍存活、身份或权限不明时保持 UNKNOWN、保全记录、由负责人或维护方介入，零重发。[C07][C08][C13][C18][C20][C22]

## 4. 一项待批准的动作与验收计划

动作是 **在 241 的 GPU1 上用一份已冻结影子包执行一次 A/B**。建议当前选择暂缓。补齐前置件后，使用原候选解释器 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，在批准的隔离入口内，以 `-B` 调用已核 `shadow/start_shared.py` 的落位副本。入口参数是一个真实 `lab_root` 和精确的 `--lock-sha256`、`--approval-sha256`。它检查站点、身份、隔离、空间与包字节后，独占创建并持久化 `records/attempt_started.json`，此刻消费一次，随后进入 bind 的 `control/shadow_sequence.sh`。此次包未指定有效批准摘要或可运行的远端完整命令。[C01][C07][C08][C17][C18][C22]

目标 GPU1 BDF `00000000:04:00.0`、UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。SSH 2847 的 25,787 MiB 可用快照仅供背景。现场 watcher→start→job 逐层核同卡、至少 16,384 MiB、MPS 与本账户占用，job 复查 `free_enough:A` 后才允许 launcher。未知或不足按原逻辑等待或停止，无预约。输出盘至少 154,294,967,296 字节可用，宿主回执预留 256 MiB。沿用 CPU 前置 900 秒、GPU 阶段最多 2,580 秒行动加 120 秒退出、合计墙钟最多 3,600 秒。写入预算 4 GiB 影子作业、1 GiB fixture、1 GiB 回执，合计 6 GiB。实际 shadow 输出挂载和用量须重新核，不把已验 CPU 路径的盘读数延伸为影子实测。[C07][C08][C12][C13][C17][C18][C22]

| 单次验收 | 启动前可冻结 | 尝试内正例与单项反例 [C07][C08][C17][C18][C19][C20] |
|---|---|---|
| A1 | 影子入口、源/数据 SHA、只读挂载、隔离与统计、审批 | 实际同身份与约束成立。单改任一链接渗出影子范围应拒绝。 |
| A2 | 正确 GPU 身份、动态门及原三层阈值 | 真实 watcher/start/job 顺序与同 UUID。单改可用显存为 16,383 MiB 应保持等待。 |
| A3/A4 | 持久账、监督识别与退出、原 120 秒观察窗口 | 一次分离、真实 PID 身份和 120 秒后仍为同 job；若先退出，A3 待证。单改 start ticks 不并案，缺回执为 UNKNOWN。 |
| B1/B2/B3 | 真实必需键、形状和候选入口字节；观察器与判定器固定 | 同 entry 的逻辑 CUDA 对物理 UUID、同一实例首批状态、保存预算、前后 RNG 和 allocator 不扰动、实际首次前向先于首步记录。单改 step、allocator 或 I7 绑定按原标准失败。完整仓库历史与正式重建的 I6/X1 不由这次合成演练验收。 |

## 前提文件与操作扫描

验收计划依据已接受 r2 的 A/B 正负例，文件与逐件 SHA 在本次清单，动态判定完成后须在尝试前另行冻结现场检查计划。CPU 关闭依赖原计划、报告及 SSH 2845。模型规格依赖绑定 CPU 输入、两个候选源码、已绑定 BaseDataset 与 YAML、实际本地生成记录。隔离与文件缺件依赖 SSH 2847 的请求、原输出、退出码和静态入口。A/B 当前可审批性依赖共享方案、代码与本次清单。[C01][C03][C04][C05][C06][C07][C08][C12][C13][C14][C15][C16][C17]

本次 Codex 自用扫描记录了请求 2847 的第 1–82 行、stdout 第 1–8 行和空 stderr。台北时间 2026-11-25 00:13:56–00:13:57，退出码 0，破坏性命令模式零项。缺目录有点名 `lstat` 原输出。未打开的文件为保护的数据、正式签署、未识别的委托域和其他账户目录。其他操作限点名本地读、摘要校验与本地合成材料生成。此前一次无绑定路径的本机 `h5py` 导入检查缺包，生成器使用既有离线包中的明确来源，未安装依赖。扫描不覆盖其他会话或未点名 cgroup，未向服务器写入、运行启动入口、创建尝试标志或占卡。既有 poll4 独立，生产 HOLD，C 留至 M_Y。[C01][C11][C12][C13][C15][C16][C17][C23]

```claims
C01 | sha | GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md | 2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662
C02 | sha | CLAIMS_GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.txt | 291eb6bcdd739f489acddbe3604240b5a560abf77422f61c958055aab5f67524
C03 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/REPORT_CL417_241_NATIVE_CPU_RETEST_R2.md | be6eb425a8ed272e6496ae4df84e3acb1191218159b4de003025a9f219122737
C04 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/RUN_PLAN_241_NATIVE_CPU_RETEST_R2.md | 49470bc59db794e4035ede6b4d05dfaaea0bc545832b69473c3cf8ca1f8abeef
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/stdout.txt | 7c44a2934d9c839fcdcfdeeb943ac93065240dd7a3f2ed50c0afa2d5cc536fc1
C06 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/REPORT_CL417_SHARED_GPU_BINDINGS.md | 66ddf836d9bd29db4076bcb4d1f87df4d8617e16d213a113faa04bb69a9c5ec8
C08 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C11 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/read_241_model_and_isolation.sh | 7d424755db7b250312c50f4d7a129a348cb7a44b8e3ea0af111c7433c6e5c87f
C12 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/records/input_checks.jsonl | 3eb7c648882ab33a904d2894153d8d62f105b5a0cc6e5826b2f8cf1210841abc
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2847_10.4.42.241/stdout.txt | 5dcb9d738a4ecc9e441da544256e30f592e391a798ab6e995154f03e3d66323c
C14 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/records/autobot.py | ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431
C15 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/records/base_model.py | 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65
C16 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/records/generated_fixture.txt | a60657f05d4bd4b931eafde6afb09eecdf2a825fca570565b6ee5ba4a90626ab
C17 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/DECISION_INVENTORY.json | 521d422b40d3ecdb1adbee36738ccf484c2d3e856a6ded44d931c65585f96e30
C18 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C19 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/check_shared.py | 193f7871a14d974b6dea2c8cd43a2f745df4738dbb1cf49887358b9db3f541ca
C20 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/observe_shared.py | 58d7af37818f6f66c33bd3d349908b89f63147fe70c93267dd1c29c00219ef44
C21 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/records/inventory_checks.txt | 4920f113686e73f4066fb96f8d27a6b6d9d1a636df7eafb7bf72f541d699373b
C22 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/shared_contract.json | 49300db5a89f0b43a7aa43f1ac6fe3f9e8c8caace9ea73329a04b1167287b7a5
C23 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2847_10.4.42.241/meta.json | 4803bcdcd7c5c17b51c8cd7e6acf9f98892f9865aa218284df5c908f3f1fc0af
```
