# CL250 阶段 B 恢复报告

阶段 B 已完成。两颗种子各生成 5,858 个超集窗口、2,505,514 个动作的 `xy30` 账本，B1–B3 全部通过。运行标识为 `phase_b_r3`，241 输出目录为 `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/`。开始时间为 2026-11-18 10:25:41.777998，结束时间为 12:51:04.764128，均为 UTC+08:00。

补充 03 的实测 SHA-256 为 `bea5fee8863dd286f503bc86a9102505eafe2d39db61fe34ee8aff697bcc38fa`。开工前核对上一轮 `SHA256SUMS_CL250.txt` 所列 159 个文件，全部吻合。241 上的 5,858 份输入缓存逐份核对元数据和 NPZ 的 SHA，超集及阶段 A 交付物按已绑定的完成标记逐项核对，全部吻合。输入缓存索引仍为 `cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f`。

阶段 A 直接复用。旧 `STOP_phase_b` 的 SHA 保持为 `f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a`。新程序只在新输出目录读取本轮停止标记。已交付的 `REPORT_CL250.md` 保持 `0b81752d6188024d6f1c6be979a71d838eafa4c27ed35289b895a602a102cbbb`，`REPORT_CL250_STOP_03.md` 保持 `ed1ea4e833de2b6aaea1462279e3860978fe0bba5e068d4f3523094264b602a5`。

本轮先以 `phase_b_r2` 启动。B0 通过后，读取交接文件时因恢复脚本误用了新输出目录而报 `FileNotFoundError`，该轮生成的前向结果数为 0。修正为从原输入目录读取交接文件后，通过独立的新标识 `phase_b_r3` 重新执行完整 B0。保留 r2 的脚本、日志和停止标记。修复涉及路径与运行标识，动作构造与模型计算继续调用原绑定工具。原 B0 的终态、lineage、日志和 checkpoint 核对函数与选卡函数通过 AST 比对一致。B1 增加补充 03 所需的重复输出逐位一致断言。

新一轮 B0 使用新读取的证据，核对耗时 4.398 秒。两颗种子的结果如下。

| 种子 | 终态 | checkpoint_complete | 最后 epoch | console 异常计数 |
|---|---|---:|---:|---|
| 20261006 | `completed_finished` | 100 | 100 | out of memory、Traceback、nan、killed 均为 0 |
| 20261007 | `completed_finished` | 100 | 100 | 同上，均为 0 |

20261006 的最后 checkpoint 为 `/home/thsxw/womd_training/cl213/restart_v2/womd-s20261006-v2/runtime/womd-s20261006-v2/checkpoints/epoch=100-bff8acaf18c8744c3.ckpt`，实测 SHA-256 为 `6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567`，与 lineage 一致。lineage SHA 为 `654a42b0f2b707d3c08919690122eb7a812d8a26f346c978d4ff27478043c3c2`。

20261007 的最后 checkpoint 为 `/home/thsxw/womd_training/cl213/restart_v2/womd-s20261007-v2/runtime/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt`，实测 SHA-256 为 `980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d`，与 lineage 一致。lineage SHA 为 `bbd8a046e5e9f66c7bd4df4c910ee09c4fb614aff32583e14e95a1ef01aa94d0`。

第三颗种子 20261008 的 `launch.json` 存在、终态文件尚不存在，entry PID 588710 正在运行。按主派发选择没有 WOMD 训练进程的 GPU 0，UUID 为 `GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f`，B0 选卡时余量为 9,446 MiB。每个模型进程启动前重新核对该卡余量至少 8 GiB，batch 固定为 128。

| B0 时 GPU 0 的同卡进程 | PID | 显存 MiB |
|---|---:|---:|
| VLLM::EngineCore | 1923480 | 15,290 |
| sf_server_cu128 Python | 1141431 | 7,382 |
| Xorg | 1698 | 4 |

模型与 UniTraj 源码逐项核对各颗实际训练配置内的绑定。加载最后 checkpoint，数值设置为 `highest`、确定性算法、eval 模式。两颗顺序运行，批次限于单一窗口。

| B1 核对 | 20261006 | 20261007 |
|---|---:|---:|
| S0 输入逐位一致 | 5,858/5,858 | 5,858/5,858 |
| 重复前向完整 S0 轨迹和模态分数逐位一致 | 5,858/5,858 | 5,858/5,858 |
| 重复轨迹最大差、模态分数最大差 | 0、0 | 0、0 |
| Top-1 槽位不一致数 | 0 | 0 |
| 删除后写回逐位复原 | 77,678/77,678 | 77,678/77,678 |
| 槽位与原始 Track.id 一致 | 5,858/5,858 | 5,858/5,858 |

每颗动作数为原生 5,858、删除 77,678、替换 2,344,300、顺序对照 77,678，合计 2,505,514。账本格式保持 `xy30`，每窗另存完整 S0（6 模态 × 60 帧 × 5 参数）。原生、删除、替换使用 CL131 绑定的 `run_window` 和动作语义，顺序对照沿用 CL197 的构造。

| 种子 | B1 阶段秒数 | 账本前向阶段秒数 | 账本逻辑字节 | 文件分配字节 |
|---|---:|---:|---:|---:|
| 20261006 | 1,431.744 | 3,041.750 | 3,772,781,399 | 3,784,982,528 |
| 20261007 | 1,496.810 | 2,710.961 | 3,772,781,399 | 3,784,982,528 |

阶段用时包含动作构造、数值核对和文件 I/O。文件分配字节按账本文件的块分配量求和。两颗均无已完成分块续跑，续跑窗口数为 0。

B3 逐窗动作数与阶段 A 一致；每颗账本的 S0 轨迹及模态分数与 B1 输出逐位一致；预测输出均无 NaN/Inf。完成后另行回读两颗共 11,716 个账本分块，逐个核对 INDEX 中的文件 SHA、存储形状、完整 S0、有限值和输出字段集合，全部通过，用时 66.242 秒。两颗 `ACTION_IDENTITIES.jsonl` 逐字节相同，SHA-256 为 `018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5`。

| 产物 | SHA-256 |
|---|---|
| 20261006 INDEX | `a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9` |
| 20261007 INDEX | `e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb` |
| 20261006 HEADER | `54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1` |
| 20261007 HEADER | `d1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307` |

补充 03 第 8 条的代码审读结果如下。

| 路径 | 共用评估配置 `seed` 的读取情况 |
|---|---|
| `prepare_inputs_cl250.py` 第 61、66、76 行及 `train_entry.py` 第 314 行 | 解析实际训练配置时读取该字段，复制到共用配置，并参与配置差异记录 |
| `Stage0Dataset`、绑定 `base_dataset.py` 的 `preprocess`（第 154 行起）与 `process`（第 350 行起） | 输入数值构建路径没有读取该字段；`load_data` 在包装器中为空，目标分支为 `only_train_on_ego=True` |
| `native_rows.py` 第 129 行起的 `recompute` | 复制配置并调用原生预处理，数值路径没有读取 `seed` |
| `window_candidates_cl250.py` 的抽查 | 使用显式固定的 `RandomState(20261114)` |
| `model_adapter.py` 第 85 行起及绑定 `autobot.py` 构造函数、`_forward` | 从绑定 YAML 创建模型、严格载入 checkpoint；前向没有读取共用评估配置或其 `seed` |

因此，共用配置中的 20261006 `seed` 用于配置复制与记录，未参与本次输入张量或模型前向的数值计算。前向脚本的命令行 `seed` 用于选取各颗 checkpoint 和命名输出。绑定 `base_dataset.py` 第 1043、1090 行的 `set_seed(cfg.seed)` 位于可视化和数据划分入口，本任务没有调用。两颗 B1 的 5,858 个窗口均逐位重复一致，满足补充 03 指定的前向核对口径；此次审读没有增加额外前向。

本轮依主派发定义的未来真值取用 0 次，评分取用 0 次。前向只加载已经清零未来段的历史输入缓存，经 `model_adapter.py` 第 34–43 行构造 `ego_in`、`agents_in`、`roads`，第 57 行调用 `_forward`。账本字段检查只见模型输出、Top-1 和动作身份。本轮未启动原始场景输入进程，原 `INPUT_PROCESS_ACCESS.jsonl` 的 SHA 保持 `598be7b7c8f9305ad8e5166bcd9bf127fd6b9c122cb1773fb24192451c229f70`。

`/mnt/evo` 在成功轮开始时可用 379,893,817,344 B，完成时可用 346,431,164,416 B，回读完成时可用 346,426,675,200 B。格式按已冻结的 `xy30` 执行。逐窗口写入前检查 70 GB 实际剩余线，阶段启动前核对预留空间。本轮远端观测间隔均至少 20 分钟；r2 的一次错误诊断按已定位的路径故障执行。

241 的新输出清单保存在 `phase_b_r3/ARTIFACT_INVENTORY.jsonl`，SHA 为 `eda114fa58250204a1132f207c77796f7488742094a19e073cb4fde88a6dc15c`。本轮 Python AST 检查得到主派发禁止的评分与统计调用、导入均为 0。逐窗、逐动作产物留在 241。两颗 `DONE_ledger_<种子>` 和 `DONE_phase_b_r3` 已写入，总控已退出。

本机证据为 `VERIFICATION_PHASE_B_CL250.json`、`RUNTIME_BINDINGS_PHASE_B.json`、两轮恢复脚本及差异文件，SHA 清单为 `SHA256SUMS_CL250_PHASE_B.txt`。
