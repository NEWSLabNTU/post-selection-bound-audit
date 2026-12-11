# CL671 nuPlan 场景库与 Wayformer 构建记录摸查 · 2026-11-27
级别 1 — 主机选错会浪费构建时间，可在构建派发前重新核实。
Action: read-only

按 CL674 继续原派发，保留此前停止记录。[C18] [C17] [C19]

**主机选择依据。** 243 同时有全部 20 个历史训练入口和开发集目录，/mnt/disk1 可用 5.225 TB（十进制）。241 的开发集位于 /mnt/evo，该分区可用 50.2 GB。243 有直接的同批构建记录。第 0002–0020 批入口为索引目录，场景实体今天是否仍在映射目标处未证实。现有证据不足以确认两机开发集逐文件相同，也不能直接给出 MTR 工期。[C01] [C02] [C11] [C12]

## S1 · 训练入口逐批核对
下表各行主机均为 243。历史行号来自已部署的 evidence/inputs/wf_config_v4.json，路径从每批 scenario_root 提取。现场逐个 stat 完整路径，仅测试目录类型。SSH 行号指本报告附件 stdout_243.txt。11 月 22 日逐批源文件大小的历史取证见 raw/s11/p2_243.txt；它使用了各批绑定清单。[C01] [C11] [C15]

| 批 | 历史根目录 | 配置行 | SSH 行 | 当前目录状态 |
|---|---|---:|---:|---|
| 0001 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001` | 31 | 25 | directory |
| 0002 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index` | 60 | 26 | directory |
| 0003 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0003/scenes/index` | 86 | 27 | directory |
| 0004 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0004/scenes/index` | 112 | 28 | directory |
| 0005 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0005/scenes/index` | 138 | 29 | directory |
| 0006 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index` | 164 | 30 | directory |
| 0007 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0007/scenes/index` | 190 | 31 | directory |
| 0008 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0008/scenes/index` | 216 | 32 | directory |
| 0009 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0009/scenes/index` | 242 | 33 | directory |
| 0010 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0010/scenes/index` | 268 | 34 | directory |
| 0011 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0011/scenes/index` | 294 | 35 | directory |
| 0012 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0012/scenes/index` | 320 | 36 | directory |
| 0013 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0013/scenes/index` | 346 | 37 | directory |
| 0014 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0014/scenes/index` | 372 | 38 | directory |
| 0015 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0015/scenes/index` | 398 | 39 | directory |
| 0016 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0016/scenes/index` | 424 | 40 | directory |
| 0017 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0017/scenes/index` | 450 | 41 | directory |
| 0018 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0018/scenes/index` | 476 | 42 | directory |
| 0019 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0019/scenes/index` | 502 | 43 | directory |
| 0020 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0020/scenes/index` | 528 | 44 | directory |

0001 的历史 SHA 清单还列出了根目录下 scenarios 中的场景文件。0006 的旧报告明确说明副本 B 只有 index，writer 经 mapping 找场景。其余索引目录也只按已测的层级报告。[C16] [C04]

## S2 · 开发集

- 241，`/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1`。现场状态 directory。历史出处为补充 13 第 121 行。[C03] [C12]

- 243，`/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1`。现场状态 directory。历史出处为补充 13 第 122 行。[C03] [C11]

历史大小为 241 的 11,124,978,405 B 和 243 转引的 11,124,966,117 B。此次没有重测大小或内容。[C03]

## S3 · 转换出处
0001 的配置以 start_tokens 绑定输入；0002–0020 各批配置指向自己的 conversion_binding.json 并记录摘要。转换时的 ScenarioNet 版本或提交、实际转换时刻，训练 20 批与两个开发集副本均未取得。以下四个本地目录按记录名称查找未命中独立转换绑定或清单原件：records、raw、remote、evidence。检索边界见 lookup.py。[C01] [C06]

开发集目录名中的日期不能确定转换时刻。补充 11 的包及模块核对发生在运行 writer 时，补充 13 描述开发集构建时使用的源码。它们没有建立版本与场景转换作业之间的对应。逐字引文见附录。[C05] [C03]

## S4 · Wayformer 耗时与输出
单位为实际尝试耗时（秒）及该次成功产物 0.h5 的字节数。主机 243。各批可以重叠执行，秒数不能直接相加作为日历工期。[C02]

| 批 | 成功尝试 | 耗时 s | 输出 B | 终报行 |
|---|---:|---:|---:|---:|
| 0001 | 2 | 2451.4 | 23,854,441,378 | 784 |
| 0002 | 1 | 8854.4 | 56,403,701,464 | 785 |
| 0003 | 1 | 16534.9 | 56,255,469,603 | 786 |
| 0004 | 1 | 17168.0 | 51,272,174,353 | 787 |
| 0005 | 1 | 15350.0 | 51,857,474,945 | 788 |
| 0006 | 2 | 18649.5 | 62,919,169,279 | 789 |
| 0007 | 1 | 30973.3 | 57,569,766,353 | 790 |
| 0008 | 1 | 28434.5 | 50,803,331,814 | 791 |
| 0009 | 1 | 15613.5 | 53,669,321,675 | 792 |
| 0010 | 1 | 16270.1 | 53,206,555,667 | 793 |
| 0011 | 3 | 15776.1 | 52,787,589,507 | 794 |
| 0012 | 1 | 14082.4 | 52,943,363,611 | 795 |
| 0013 | 1 | 14134.3 | 51,343,251,189 | 796 |
| 0014 | 1 | 16631.8 | 53,580,076,368 | 797 |
| 0015 | 1 | 17587.8 | 66,192,011,175 | 798 |
| 0016 | 1 | 12523.9 | 47,587,954,783 | 799 |
| 0017 | 1 | 18117.2 | 64,381,676,609 | 800 |
| 0018 | 1 | 18653.8 | 57,102,431,121 | 801 |
| 0019 | 1 | 14840.0 | 56,241,868,147 | 802 |
| 0020 | 1 | 10827.4 | 47,575,838,025 | 803 |

0006 尝试 1 用时 **34,311.4 s**，XCHECK 失败；尝试 2 用时 **18,649.5 s**，只续做 XCHECK，复用同一份 62,919,169,279 B 产物。另有 0001 尝试 1 用时 6,290.8 s，0011 尝试 1、2 分别用时 3,147.4 s 和 2,963.9 s。20 个成功训练产物合计 1,067,547,467,066 B。[C02]

## S5 · 当场分区读数
以下为 df 的原始字节行。分区来自本线历史记录，用途为容量盘点。142 在本次可达，原探针目录已在历史任务中删除；此次仅查既有输出分区 /tmp3。未做写入权限试验。[C03] [C02]

**243**，服务器时钟 2026-11-27T22:31:07+08:00。[C11]

```text
Filesystem          1B-blocks           Used         Avail Use% Mounted on
/dev/sda1      15873632428032 10488915922944 5224690733056  67% /mnt/disk1
```

**241**，服务器时钟 2026-11-27T22:34:56+08:00。[C12]

```text
Filesystem         1B-blocks          Used       Avail Use% Mounted on
/dev/nvme1n1p1 1967846068224 1897667870720 50157445120  98% /mnt/evo
/dev/sdb1      7937302376448 3483059294208 4374210686976  45% /home
```

**142**，服务器时钟 2026-11-27T22:35:07+08:00。[C13]

```text
Filesystem         1B-blocks          Used         Avail Use% Mounted on
/dev/sdc       5952694763520 2371150766080 3521515470848  41% /tmp3
```

142 的 nvidia-smi 标准输出同时提示 GPU infoROM 警告。该主机 df 已返回且整份请求 rc 为 0。[C13] [C14]

## 验收与工程处理
预先记录的计划为 records/continue_20261127/PLAN.md，摘要见 plan_before.txt。S1、S2 对比 22 个目录并逐一改变路径；S3、S4 的每条附录引文分别做原文和单字符反例；S5 检查四条分区数据并逐个删行。原始结果为 live_check.txt、quotes_check.txt。验收覆盖所列证据；S3 的转换版本与时间仍未知。[C07] [C08] [C09] [C10]

前次 rg 位置参数带星号，系统返回错误 123。首次输出在 records/stop_20261127/first_error_event.jsonl；本次改为 `rg -n -i 'scenes/recordings|scenes/index' cl447_wayformer_train_h5_build -g 'REPORT_CL447*.md'`，匹配到 0006 的索引行。[C19] [C04]

首次回执解析把 Windows 本地 request.txt 的 CRLF 字节与包装器发送的 LF 脚本摘要直接比较，触发 AssertionError。依据纪律 E，先诊断，另存 bind_v2.py；对同三份已存回执重跑一次。原请求、stdout/stderr、返回码均核实；没有重发 SSH。首次输出 bindings.txt、诊断 request_diag.txt、原因 binding_correction.md、差异 bind_diff.txt、复核 bindings_v2.txt。[C22] [C21] [C14]

## 前提、范围与命令扫描
第 0 步：CL674 的 SHA 与收件值相同，配套回执末行为 PASS；前次停止记录与首次错误相符。0006 的 index 性质与裁定中要求核实该线索一致。[C18] [C19] [C04]

前提 S1/S2 为部署配置、补充 13、批 0001 清单及两机 SSH 输出；S3 为配置中的转换绑定、上列 CL447 报告及 metadata 名称检索；S4 为 CL447 终报附表；S5 为三机 SSH 输出。前提文件摘要由下方 claims 绑定。原始 SSH 日志的每次 request.txt 全文即发送命令范围，stdout.txt 全文为观察范围，stderr 为空。[C14]

- 243 原件 `cl131_post_seed2_tools/phase_b/ssh_log/3042_10.4.42.243/`，request 第 1–237 行，stdout 第 1–49 行。[C11]

- 241 原件 `cl131_post_seed2_tools/phase_b/ssh_log/3043_10.4.42.241/`，request 第 1–19 行，stdout 第 1–37 行。[C12]

- 142 原件 `cl447_wayformer_train_h5_build/remote/ssh142_log/0038_10.2.15.142/`，request 第 1–6 行，stdout 第 1–42 行。[C13]

背景为 CL447 的历史探针与构建记录、发布环境及核对纪律；工具为既有 SSH 包装器、prepare.py、quotes.py、verify.py、lookup.py、两版绑定解析器和本机审计脚本。未取得的前提为转换原件及映射至场景实体的本日状态。未打开场景、H5、检查点或受保护数据。未用子代理。[C06]

Codex 会话调用底单 session_calls.jsonl，扫描原件 scan.txt。实际远端命令按已绑定的请求文件逐行扫描。文本模式扫描不会展开 rg 的每个匹配文件或本机解释器依赖。截点之后的操作为本机组装、核对报告与提交门。[C20]

```text
SESSION rollout-2026-11-27T22-19-48-01a21d60-6e47-7df3-841c-6a0fe0557215.jsonl last included call 360 calls 55
REMOTE 241 request lines 19 destructive candidates observed [] expected []
REMOTE 243 request lines 237 destructive candidates observed [] expected []
REMOTE 142 request lines 6 destructive candidates observed [] expected []
```

## 附录 · S3 与 S4 逐字引文

**REPORT_CL447.md** [C04]

第 28 行 [C04]

> | `scenario_root` | `runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/scenes/index`（REPORT_CL441 中的"副本 B"） | [C04]

第 31 行 [C04]

> | `conversion_binding` | 同目录 `conversion_binding.json`，SHA `2bb4283a…0869` | [C04]

第 34 行 [C04]

> 副本 B 只有 `index/`；writer 按 mapping 的相对目录解析到场景文件，并逐个按 manifest 的 SHA 核对（`INDEX_RECOVERY_SOURCE.json` 记该批为 `task-c-index-only-v1`）。Wayformer 第 0006 批使用上表完全相同的绑定（`wf_config_v4.json` 中该批条目由 `build_wf_config.py` 直接从 CL65 配置复制，`source_config` 字段标明来源）。 [C04]

第 38 行 [C04]

> 由 `runtime/task_CL75_h5_serial/serial_config_c2r_v4_1.json`（`0dc9a652…`，构建 `0003-r2` 并列出其余批次的 C-2R 配置）逐批复制：scene_manifest、dataset_mapping、scenario_root、conversion_binding（第 0001 批为 start_tokens `9bdb210e…`）、a_targets 的路径与 SHA。19 批中 18 批的 `dataset_mapping` SHA 与 REPORT_CL441 第 3 节在磁盘上读到的 `index/dataset_mapping.pkl` SHA 一致（第 0001 批对 `ddd3190c…`）。writer 在每批开工前再按这些 SHA 核对 manifest、mapping、A 表与每个场景文件。 [C04]

**REPORT_CL447_SUPPLEMENT_11.md** [C05]

第 26 行 [C05]

> | writer 的导入链 | 在 142 上导入成功。实际导入的两个第三方源文件 SHA 与 243 相同：MetaDrive `scenario_description.py`（`f4b440f4…`）、ScenarioNet `common_utils.py`（`e5743911…`） | 同上 | [C05]

第 33 行 [C05]

> MetaDrive 与 ScenarioNet 只比了上述两个文件，没有比整个源码树。"包版本相同"不代表二进制相同：两边的 wheel 是各自架构的构建。 [C05]

**REPORT_CL447_SUPPLEMENT_13.md** [C03]

第 121 行 [C03]

> | 241 | `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1` | `du -sb` 11,124,978,405 B；2,917 个 pkl，即 2,915 个场景加 2 个索引（本次只计数；逐文件 SHA 是 CL133 时核的） | [C03]

第 122 行 [C03]

> | 243 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1` | 目录在；大小未重读，CL441 记为 11,124,966,117 B | [C03]

第 171 行 [C03]

> - 解释器是 241 自己的 `unitraj_cu128`。MetaDrive 与 ScenarioNet 用 CL133 的源码副本，1,473 个文件按 CL133 的清单重核。 [C03]

**REPORT_CL447_FINAL20_20261123_1255.md** [C02]

第 89 行 [C02]

> NOTE seconds above are attempt 2 alone (XCHECK resume); attempt 1 seconds=34311.4 [C02]

第 249 行 [C02]

> | 20 批 PASS | 1,067,547,467,066 | 20 份 PASS 回执的 `h5_bytes` | [C02]

第 251 行 [C02]

> | 0001 第 1 次（失败，保留） | 23,854,441,378 | 回执的 `writer.h5.sha256` 等于第 2 次的 `a60b7cca…`，字节数取第 2 次的 | [C02]

第 252 行 [C02]

> | 0011 第 1、2 次（失败，保留） | 52,787,589,507 × 2 | 已存列表 `raw/r26_phase.txt`（243 11-22 14:32 的 `ls`，`59c0fa18…`） | [C02]

第 258 行 [C02]

> - 0006 第 1 次与第 2 次是同一个产物目录，第 2 次只续做 XCHECK，只算一次。 [C02]

第 265 行 [C02]

> - **构建：** 20 批与门样本都在 243（`/mnt/disk1/thsxw/cl447_wayformer_h5/`）构建，同一份数据没有跨机器拼接。 [C02]

第 782 行 [C02]

> | batch | attempt | PASS (243) | records | A targets | class I | AutoBot keys | anchors | 0.h5 bytes | seconds | config | 0.h5 SHA-256 | manifest SHA-256 | file_list SHA-256 | receipt SHA-256 | [C02]

第 784 行 [C02]

> | 0001 | 2 | 11-21 11:25 | 15,772 | 15,772 | 0 | 15,772 | 1,416 | 23,854,441,378 | 2451.4 | wf_config_v4.json | `a60b7ccaada4d215…` | `68d5506be8b0f859…` | `c19fa662cefd2d76…` | `0785c635eb0d1427…` | [C02]

第 785 行 [C02]

> | 0002 | 1 | 11-21 13:53 | 37,292 | 37,291 | 1 | 37,292 | 3,622 | 56,403,701,464 | 8854.4 | wf_config_v4.json | - | `a919a83dfc2146e1…` | `e5ce9901a2ed40d9…` | `3d2ca88036713b83…` | [C02]

第 786 行 [C02]

> | 0003 | 1 | 11-21 17:16 | 37,194 | 37,193 | 1 | 37,194 | 3,826 | 56,255,469,603 | 16534.9 | wf_config_v4.json | - | `9035386436179c73…` | `43ecb410480dbd45…` | `a5de99d187fd1ae8…` | [C02]

第 787 行 [C02]

> | 0004 | 1 | 11-21 18:39 | 33,900 | 33,900 | 0 | 33,900 | 3,501 | 51,272,174,353 | 17168.0 | wf_config_v4.json | `8cb963d53af96951…` | `2687e27ffc322010…` | `bbcc1543a708ca17…` | `ef9ad3c3ddb01ac6…` | [C02]

第 788 行 [C02]

> | 0005 | 1 | 11-21 21:35 | 34,287 | 34,286 | 1 | 34,287 | 3,501 | 51,857,474,945 | 15350.0 | wf_config_v4.json | - | `919800929787102e…` | `2a71e38b4bd2fb7e…` | `9db06b44f5935bb6…` | [C02]

第 789 行 [C02]

> | 0006 | 2 | 11-22 09:58 | 41,600 | 41,600 | 0 | 41,600 | 3,532 | 62,919,169,279 | 18649.5 | wf_config_v5b.json | `681e4f084e10bb00…` | `e193cdad3d226224…` | `cf8a47f13a9fa9c2…` | `f73291c69d872081…` | [C02]

第 790 行 [C02]

> | 0007 | 1 | 11-22 07:07 | 38,063 | 38,063 | 0 | 38,063 | 3,605 | 57,569,766,353 | 30973.3 | wf_config_v5b.json | `f7e878db3e173ade…` | `e48534644b5afbae…` | `737fb755f0258d4e…` | `cf82a6284ca35f7d…` | [C02]

第 791 行 [C02]

> | 0008 | 1 | 11-22 06:25 | 33,590 | 33,589 | 1 | 33,590 | 3,617 | 50,803,331,814 | 28434.5 | wf_config_v5b.json | - | `d0ac71f8b75f910f…` | `1f5950d18336575c…` | `d291df0164d1234e…` | [C02]

第 792 行 [C02]

> | 0009 | 1 | 11-22 08:55 | 35,485 | 35,485 | 0 | 35,485 | 3,620 | 53,669,321,675 | 15613.5 | wf_config_v5b.json | `f7977cfdac1ba6c0…` | `05ab61d215a35166…` | `3ade6f952f76d95a…` | `98babe99a143a3df…` | [C02]

第 793 行 [C02]

> | 0010 | 1 | 11-22 09:55 | 35,179 | 35,179 | 0 | 35,179 | 3,538 | 53,206,555,667 | 16270.1 | wf_config_v5c.json | `23f842d32e11d4e7…` | `6964cf6236f85101…` | `3f9efdc8fba3870f…` | `e02a3aed00a8a782…` | [C02]

第 794 行 [C02]

> | 0011 | 3 | 11-22 15:22 | 34,902 | 34,902 | 0 | 34,902 | 3,731 | 52,787,589,507 | 15776.1 | wf_config_v5e.json | `865bbeb16e5c03dc…` | `a72eefe2a5d77b2b…` | `35da788887840a2c…` | `56ca7227927cd0b0…` | [C02]

第 795 行 [C02]

> | 0012 | 1 | 11-22 14:02 | 35,005 | 35,005 | 0 | 35,005 | 3,563 | 52,943,363,611 | 14082.4 | wf_config_v5d.json | `f9c38e7400e45df1…` | `e684dae2efd993f3…` | `8d317ea19664cb7c…` | `28b5d5b9b695fabf…` | [C02]

第 796 行 [C02]

> | 0013 | 1 | 11-22 19:28 | 33,947 | 33,946 | 1 | 33,947 | 3,509 | 51,343,251,189 | 14134.3 | wf_config_v5g.json | - | `90da7ae83fba3147…` | `b6b554e3a4d0bd97…` | `6f87dbda7467dcf4…` | [C02]

第 797 行 [C02]

> | 0014 | 1 | 11-22 20:10 | 35,426 | 35,426 | 0 | 35,426 | 3,744 | 53,580,076,368 | 16631.8 | wf_config_v5g.json | `14e552d151e1c7fb…` | `7fbb413c45f572d5…` | `d05bc7284e61045c…` | `286bc3a14baa76d2…` | [C02]

第 798 行 [C02]

> | 0015 | 1 | 11-23 00:22 | 43,764 | 43,764 | 0 | 43,764 | 3,708 | 66,192,011,175 | 17587.8 | wf_config_v5g.json | `ac5783c4b6a1ecab…` | `617b4252dfe0a7c9…` | `b9b76df76a19460a…` | `d5e81b5cc446a65f…` | [C02]

第 799 行 [C02]

> | 0016 | 1 | 11-22 23:39 | 31,464 | 31,464 | 0 | 31,464 | 3,605 | 47,587,954,783 | 12523.9 | wf_config_v5g.json | `ac5aa5b309bb3417…` | `b3b65e6266182670…` | `2db365461a722438…` | `4ee58923e3f61b46…` | [C02]

第 800 行 [C02]

> | 0017 | 1 | 11-23 04:41 | 42,567 | 42,567 | 0 | 42,567 | 3,782 | 64,381,676,609 | 18117.2 | wf_config_v5g.json | `612ae5cb166cd918…` | `4cae0ecbc7f6267e…` | `c2f8c237b2f5beab…` | `c902bacdc70c5a69…` | [C02]

第 801 行 [C02]

> | 0018 | 1 | 11-23 05:32 | 37,754 | 37,754 | 0 | 37,754 | 3,502 | 57,102,431,121 | 18653.8 | wf_config_v5g.json | `5f899c93419b74cd…` | `fd2c9d6c2361da50…` | `22fabbb3cc927136…` | `9e92b264bfbf0b01…` | [C02]

第 802 行 [C02]

> | 0019 | 1 | 11-23 08:48 | 37,185 | 37,184 | 1 | 37,185 | 3,538 | 56,241,868,147 | 14840.0 | wf_config_v5g.json | - | `7393e33f6a96eaa8…` | `a6faf005b008f403…` | `942ad64e32e06b20…` | [C02]

第 803 行 [C02]

> | 0020 | 1 | 11-23 08:33 | 31,456 | 31,456 | 0 | 31,456 | 2,689 | 47,575,838,025 | 10827.4 | wf_config_v5g.json | `21da51401518163b…` | `dd9dbc8dc78c2a48…` | `0a3ee0be579479a6…` | `4b6e9859f2d885d6…` | [C02]

第 815 行 [C02]

> | batch | attempt | progress failure | verification_status | 0.h5 bytes | allocated bytes | seconds | receipt from | output root reused by a PASS attempt | [C02]

第 817 行 [C02]

> | 0001 | 1 | RuntimeError: VERIFY shell returned 1 | VERIFY_FAILED | - | - | 6290.8 | local | no | [C02]

第 818 行 [C02]

> | 0006 | 1 | RuntimeError: cross-model check failed | XCHECK_FAILED | - | - | 34311.4 | local | yes | [C02]

第 819 行 [C02]

> | 0011 | 1 | RuntimeError: exit proof failed after WRITE | FAILED_BEFORE_JUDGEMENT | - | - | 3147.4 | local | no | [C02]

第 820 行 [C02]

> | 0011 | 2 | RuntimeError: exit proof failed after WRITE | FAILED_BEFORE_JUDGEMENT | - | - | 2963.9 | local | no | [C02]

```claims
C01 | sha | T5\cl447_wayformer_train_h5_build\evidence\inputs\wf_config_v4.json | b3b631b777baa5f71b4013b5123d6e414e4d0af1fb8966ef687f1f0409c901a0
C02 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f
C03 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_13.md | 5b58c466e74e7cc04fbcfaff48dc77d5be1af6b08c8ea3b2daff1e64d69d3afe
C04 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447.md | 1c56db7d01d1526d7af5d994f87e50281ddfddb9514616b68d716b21783afc37
C05 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_11.md | dbc79cecaefe0dc10d3d3f35a6f5c1c10ac059e421f509b62e17b095fd7d2ce9
C06 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\lookup.txt | 32706571417c0030b7c7e7839cfb57773c9728bc4963527066ba2f6c2ed07a75
C07 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\PLAN.md | 4126d562d7482982de239498d079aa97c8ec9143c33e8eca5ac9c76d8b8df7a2
C08 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\verify.py | f901889703a7217a9be328d793dfcc1ef178466f85503b5ac66b59d6cd34dee7
C09 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\quotes_check.txt | 13c0d540183b6a2cc0b9bc4f91ee662ac5f4d4ec644b34c30a0bb343c5fe32e3
C10 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\live_check.txt | 7fa7a5997089c42560e85402f5104fd25b39087ddd9416d2cdca77e18fc196de
C11 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\stdout_243.txt | 105f91df91749571f40445077526581e82ea34c01f0821f0649fc819517448b4
C12 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\stdout_241.txt | 207ad44ca9b31b03743d2236663c5165aed33def565cc7baca1071dfe481d6e6
C13 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\stdout_142.txt | 1a529ef56866b55ca8182a2e7261e66a903397c9e256b8e8e0038dd05fa916f8
C14 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\bindings_v2.txt | 4c2db9ede433ee9b3de0068035ba6fb48aa2f6b694ec528ab035c7f726e25be9
C15 | sha | T5\cl447_wayformer_train_h5_build\raw\s11\p2_243.txt | efe4757e9801be6aad8f87f3e11b642d9f575c94cbc1d28f8fd9b1e65b4332d7
C16 | sha | T5\cl447_wayformer_train_h5_build\evidence\s13\inputs\inputs_0001.sha256 | 0980afb43382ae47a673991734c2ef645323990630d883ce1792eded6925fc15
C17 | sha | T5\cl671_mtr_design_draft_and_scene_survey\DISPATCH_CL671_NUPLAN_SCENE_STORE_SURVEY_r2.md | 853e3f8c3dd1e47075104086c78fc0aceffd4afd251f47b6f4c8653fbe1383f4
C18 | sha | T5\cl674_survey_ruling_design_r4_womd_survey\RULING_CL674_SCENE_SURVEY_CONTINUE.md | f3f48fa39546df565fa732701898460b155c051f49ffc78f8a5a8c448542ebb9
C19 | sha | T5\cl671_mtr_design_draft_and_scene_survey\STOP_CL671_SCENE_SURVEY_20261127.md | fefcb9f6fdc69d57ab32332088378b2b53f989bd4496dc6b35f624817f1b1ee2
C20 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\scan.txt | 5e47932e36781b6ce0b3adbe27b1ae5abdd71bd037f6f19d9af8f755840d374a
C21 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\binding_correction.md | 7a10b386d22a6ea7b72473fa09362e778e14773801788186cb80c7713f23b45a
C22 | sha | T5\cl671_mtr_design_draft_and_scene_survey\records\continue_20261127\request_diag.txt | fa2ddfb92939fe914eb08427bfda66e6d1b32f7835987d73164bf54d3da5e900
```
