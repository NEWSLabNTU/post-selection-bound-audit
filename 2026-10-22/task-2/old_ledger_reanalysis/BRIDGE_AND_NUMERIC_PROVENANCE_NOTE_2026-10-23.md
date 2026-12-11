# 旧账本桥接与数值来源核清

状态：**PASS_WITH_SCOPE_GUARD**。仅核实旧 dev80 账本；不新增前向，不外推到新模型。

## 1. “1,866 条”到底是什么

它不是 933 个 swap 文件加 933 个 delete 文件，而是 933 个窗口各两个文件：SF 474 个窗口、WF 459 个窗口，每窗一个 `complete.json` 和一个 `gains.npz`，共 1,866 文件、21,267,108 bytes。SF `gains.npz:D/J1` 完整含 171,288 个合法 swap 动作，WF 完整含 171,475 个；所有 `complete.json` 状态均为 `passed`。`H_CACHE_SOURCE_MANIFEST.json` SHA256=`7ee3ca5129603e8751b266d0f31c3fdfc6d22f9fe23af9910aef69b16fd9b4b5`，本轮重新逐文件验证 size+SHA 1,866/1,866。它们早已由 `q1_subset_comparison_v1/inputs/h_cache` 独立完整取回，不依赖本次停止的 919 MB 目录下载。

delete 数据另来自 `h_run_v1/formal/records_SF.csv`（SHA256 `9d59ff74e3bd5e7625c2678798abe9c7ddec104a180b3dce62b6ef18658a5a7e`）与 `records_WF.csv`（`0f1bcc2dfe9befa332ff1e1c5bc3d096aebec9fae59f80821389d5308b83ca54`）。二者分别含每窗 K 个删除前向。

## 2. 跨 run 桥接证据

- checkpoint 完整哈希相同：SF `a5948d2b...f4c9`，WF `8b3cabd5...a01b0`；data-size `teacher_manifest.specs` 与 h_run `inputs_manifest` 对同一路径给出同一 SHA256。
- 两批均为 torch `2.7.1+cu118`、RTX 4090、TF32 off；h_run 明确 deterministic、FP32、batch=1、eval。h_run 直接从 `data_size_learning_curve_v1/data/{model}/{sid}/native.npz` 读同一输入，并把 `agents=[ego; pool[selected ranks]]`、30 帧 Top-1 ADE、K(SF=18, WF=19) 固定。
- h_run 的独立 baseline replay：SF 474/474、WF 459/459 的 J0 与缓存逐窗精确相等（最大差 0）；重复前向最大差 0。所有 oracle 行的 N/K、outgoing token、incoming token 与 `complete.tokens[rank]` 逐窗一致，失败 0。
- Q2 已发布动作先桥接：在 474 SF/459 WF 窗口内，P_swap、P_del、B_in、H_cv 的每个实际非弃权动作及 S0/弃权缓存值均能由完整 swap cache 或 h_run delete ledger 逐行恢复，最大差 0。之后真实重新前向的既有 `bridge_gate.json` 为 6,531 行通过，Top-1 最大绝对差 `7.688999176e-6 m`，无一超过 `2e-5 m`。

这些证据足以允许在旧批次内把 stored swap 与 h_run delete 配对；它不允许跨到新 WF/AutoBot 或不同人口。

## 3. 权重、seed、noop

- 汇总是先窗口值、再 recording 内等权均值、再 recording 等权；SF 474 窗/59 recordings，WF 459 窗/58 recordings。
- oracle H 本身无训练 seed。Q2 学习策略才有三个 seed；不能把 oracle 分解称作三 seed 平均。
- SF 无 noop。WF 2 个 oracle-noop、H=0；全人口 `W(H)=0.143209049`。先前 `0.143339742` 是仅 457 个 active 窗的均值，差异是 noop 人口，不是数值漂移。
- 全人口 WF：`W(G_del)/W(H)=0.611687`，`W(F)/W(H)=0.388313`；SF 分别为 `0.693712`、`0.306288`。负收益未截断。
- 同-outgoing 随机量仅对 active 窗定义：固定 oracle outgoing，对该窗 `N-K` 个合法 incoming 的完整缓存精确平均。noop 无 selected outgoing，因此不人为补一个随机值。

机器审计：`BRIDGE_AND_PUBLISHED_ACTION_AUDIT.json`；复核脚本：`audit_bridge_and_published_actions.py`。
