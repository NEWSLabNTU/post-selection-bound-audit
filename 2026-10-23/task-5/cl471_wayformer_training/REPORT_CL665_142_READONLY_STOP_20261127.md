# CL665 r4 甲部 142 只读核对与停步报告（2026-11-27）

Tier 1 - 源码、数据位置或显存认错会影响 MTR 训练安排，恢复依据为启动前的重新核对。
Action: none

## 1. 第 0 步与停步

派发文件 SHA-256 与用户提供值、旁边的 CLAIMS 回执一致，回执末行为 `RESULT: PASS`。本机对照支持如下前提：正式入口资料指定该 UniTraj 树，T1 日志完整保留了 `base_dataset.py` 的摘要子对象，C13 清单有 39 行，C15 历史差异记录显示 worker 数的改动。C11 和 C12 确实记录 241 的路径，文档没有用这些记录断定 142 的当前数据位置。r4 已去掉 r2 中与一层列名限制冲突的 `du`，并明确用不导入包的方式解析。共卡是负责人提出的条件性设想，本次回报的显存只作快照。未发现与这些理由相矛盾的具体证据。派发正文读到甲部末尾 [C01] [C02]。

**按纪律 D 停步。** 为区分 `data` 与截断前场景库，我实际执行了下列本机命令。递归范围包含 `remote/ssh142_log`，触及了没有逐个点名的历史 SSH 回执。输出实际显示 CL471 旧回执中的进程命令行、训练 H5 路径、文件大小和重打包记录，涉及目录编号 0019、0048、0049、0071、0104、0105。屏幕输出经过 `Select-Object -First 25` 截取，因此不能把可见命中当作实际搜索的文件全集。上述可见输出未显示场景文件内容或评估标签。原命令与原始工具输出保存在本机 Codex rollout 的工具调用第 494 行及结果第 499 行 [C03]。

```powershell
rg -n -m 6 -F '/tmp3/thsxw_wf/data' .\ENTRY_DIFFERENCES.md .\REPORT_CL471_CL591_LAUNCH_01_20261123.md .\PROMPT_CL471_wayformer_formal_training_142.md .\remote .\checks | Select-Object -First 25
```

该次越界以后停下后续核对。A1、A2、A4 的下列结果及反例均在此前产出。A3 源码已采集和读到，逐字引文反例尚未运行。本报告保留阶段性结果供审查方裁定。

## 2. 甲 1 前提与观察范围

唯一的远端调用为 SSH 回执 **#158**，21:28:31–21:28:33（台北时间），远端 rc=0，stderr 为空。先运行一次 `nvidia-smi -q -x`，随后执行只读采集。原始输出位于 `remote/ssh142_log/0158_10.2.15.142/stdout.txt`，命令原文和摘要位于同目录 `request.txt`、`meta.json` [C04] [C05] [C06]。

- **UniTraj。** `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch` 存在，现实路径与声明路径相同。用训练解释器 `/home/thsxw/cl464/venv310/bin/python`，按入口记录重建搜索路径，用 `PathFinder` 得到唯一包路径 `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj`，两个目标包均未导入。该方法跳过站点初始化，使用显式训练路径。另一个树只知道 CL471 入口说明里提到的 `src_patched`，其当前存在性未核。原始输出第 2 行 [C04]。
- **ScenarioNet。** 解析到 `/home/thsxw/cl464/src/ScenarioNet/scenarionet`。版本 **0.0.1**，取自该包的 `scenarionet.egg-info`。原始输出第 2、46 行 [C04]。
- **/tmp3/thsxw_wf。** 一层共 15 个目录。实际列出 `cl471`、`data`、`ddptest`、`dry`、`formal_logs`、`formal_tmp`、`formal_v3_2`、`gates`、`pilot`、`pilot2`、`pilot3`、`repack`、`tools`、`train`、`xfer`。原始输出第 3 行 [C04]。
- **截断前的 ScenarioNet 场景库。** nuPlan 训练、nuPlan 开发、WOMD 训练三类在 142 上均 **判断不了**，一层目录名无法给这三类分别绑定目录。`data` 和 `repack` 是本线已知的 Wayformer H5 输入、重打包目录。`pilot*` 等泛用名称无法判定。C11 历史记录指向 241 的 nuPlan 开发清单，C12 指向 241 的 WOMD 训练转换域。没有进入 142 的这些数据子目录 [C02] [C04]。
- **`df -P /tmp3`。** 第 4 行返回 `/dev/sdc        5813178480 2315006212 3439550660      41% /tmp3`，单位为 1 KiB 块 [C04]。

## 3. A1 和 A2

**A1 上游 C13 对比为 38 相同、1 不同。** 39 个清单路径均在解析出的树内找到并按原始字节计 SHA-256。`config.yaml` 也相同。采集原始输出第 5–45 行，其中 39 个 `SHA` 行，逐行实际值及对照值附于 `records/cl665_r4_20261127/A1_A2_A4_compare.txt` [C04] [C07]。

| C13 路径 | 与上游 dea7c744 清单 |
| --- | --- |
| `setup.py` | 相同 |
| `unitraj/configs/config.yaml` | 相同 |
| `unitraj/configs/method/MTR.yaml` | 相同 |
| `unitraj/datasets/MTR_dataset.py` | 相同 |
| `unitraj/datasets/__init__.py` | 相同 |
| `unitraj/datasets/base_dataset.py` | 不同 |
| `unitraj/models/__init__.py` | 相同 |
| `unitraj/models/mtr/MTR.py` | 相同 |
| `unitraj/models/mtr/MTR_utils.py` | 相同 |
| `unitraj/models/mtr/__init__.py` | 相同 |
| `unitraj/models/mtr/loss_utils.py` | 相同 |
| `unitraj/models/mtr/motion_utils.py` | 相同 |
| `unitraj/models/mtr/ops/__init__.py` | 相同 |
| `unitraj/models/mtr/ops/attention/__init__.py` | 相同 |
| `unitraj/models/mtr/ops/attention/attention_utils.py` | 相同 |
| `unitraj/models/mtr/ops/attention/attention_utils_v2.py` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_api.cpp` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_func.cpp` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_func.h` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_func_v2.cpp` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_func_v2.h` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel.cu` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel.cu` | 相同 |
| `unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu` | 相同 |
| `unitraj/models/mtr/ops/knn/__init__.py` | 相同 |
| `unitraj/models/mtr/ops/knn/knn_utils.py` | 相同 |
| `unitraj/models/mtr/ops/knn/src/knn.cpp` | 相同 |
| `unitraj/models/mtr/ops/knn/src/knn_api.cpp` | 相同 |
| `unitraj/models/mtr/ops/knn/src/knn_gpu.cu` | 相同 |
| `unitraj/models/mtr/ops/knn/src/knn_gpu.h` | 相同 |
| `unitraj/models/mtr/transformer/__init__.py` | 相同 |
| `unitraj/models/mtr/transformer/multi_head_attention.py` | 相同 |
| `unitraj/models/mtr/transformer/multi_head_attention_local.py` | 相同 |
| `unitraj/models/mtr/transformer/position_encoding_utils.py` | 相同 |
| `unitraj/models/mtr/transformer/transformer_decoder_layer.py` | 相同 |
| `unitraj/models/mtr/transformer/transformer_encoder_layer.py` | 相同 |
| `unitraj/train.py` | 相同 |
| `unitraj/utils/utils.py` | 相同 |

**A2 与 C14 对照相同。** `base_dataset.py` 在 142 上的观察值和脚本从本机 C14 提取的对照值相同，完整摘要见比较输出。C13 对同一文件的上游摘要与这两份不同。本次对比使用存档对照，未连接 241。C14 的总行后半截有截断，脚本提取完整的目标 JSON 子对象 [C07]。

A1 与 A2 各保存一份目录内源码原始字节作正例，分别是 `position_encoding_utils.py` 和 `base_dataset.py`。正例均匹配，分别改一个字节的两份草稿副本均报不同。输出位于 `records/cl665_r4_20261127/A1_A2_controls.txt` [C08]。

## 4. A3 阶段性读码

初读显示，常规车道条目记录中心线、polygon 和左右邻车道 ID。常规 roadblock 车道的左边界按边界 ID 单列为坐标折线，roadblock connector 跳过这个分支。代码没有为每条车道按左右各保存一条边界，也没有在车道记录里保存边界在中心线上的起止下标。另有道路块与交叉路口并集的外围折线，其构造和逐车道的左右边界分开 [C04]。

依据是 `/home/thsxw/cl464/src/ScenarioNet/scenarionet/converter/nuplan/utils.py`，存于 SSH 原始输出的 SOURCE 记录第 53 行。源码第 159–163 行把边界的 `discrete_path` 变成坐标点，第 229–242 行构造车道记录，第 243–251 行处理单列的左边界，第 290–298 行生成外围折线，第 527 行写入 `MAP_FEATURES`。**派发要求的逐字引文对比和改一字符反例未执行。A3 尚未完成验收。** [C04]

## 5. A4 资源读数

观察时间 **21:28:33（台北时间）**，驱动时间戳为 21:28:32。本账户进程数为 GPU XML 里的 PID 与同次采集本 UID 的 PID 取交集，按物理卡去重。GPU 0 按已存 CL471 watcher 读数有一个 MIG 子实例，卡数对比按两张物理卡。表格只反映该时点 [C04] [C07]。

| 物理卡（总线） | 型号 | 总显存 | 已用显存 | 本账户进程数 |
| --- | --- | --- | --- | --- |
| GPU 0（00000000:01:00.0） | NVIDIA A100-PCIE-40GB | 40,960 MiB | 33,030 MiB | 1 |
| GPU 1（00000001:01:00.0） | NVIDIA A100-PCIE-40GB | 40,960 MiB | 33,077 MiB | 1 |

一次性 `nvidia-smi` XML 在远端内存里提取字段，指定字段的未比较采集记录在原始输出第 1 行，未保存全量 XML。留存原始读数比较为 2 对 2，去掉一张物理卡的副本比较为 1 对 2。输出位于 `records/cl665_r4_20261127/A4_controls.txt`。MTR 峰值显存没有实测，共卡条件尚无结论 [C04] [C09]。

## 6. 验收计划与前提文件

执行前已落盘并记录摘要的计划见 `records/cl665_r4_20261127/ACCEPTANCE_PLAN.md`。执行后采集脚本和本地检查脚本摘要未变。采集脚本旧草稿 `probe_142.sh` 留存，未发送。发送前发现 T1 总行截断，已在冻结计划前把读取方式改为只解析目标子对象，两版草稿从未对远端重复采集 [C05] [C10] [C11]。

| 角色 | 依据与实际读取 | 支撑 |
| --- | --- | --- |
| 前提 | 派发 r4 的摘要及甲部、旁置 CLAIMS、核对纪律 v4 | 第 1 节，授权、停步、报告范围 |
| 前提 | CL471 `ENTRY_DIFFERENCES.md`、`remote/make_config_v2.py`、`entry_v2/train_entry.py`、`entry_v2/entry_launcher.py` 的路径和解析段落 | 第 2 节，训练解释器、训练搜索路径 |
| 前提 | C09–C12 的本机位置证据，及 CL471 转运与重打包用途片段 | 第 2 节，历史路径与当前判断的界线 |
| 前提 | C13 上游摘要清单、C14 `raw/t1_imports.txt` 的目标子对象，C15 差异记录 | 第 3 节，各摘要的对照来源 |
| 前提 | 142 回执 #158 的 request、stdout 第 1–54 行、meta 与空 stderr | 第 2–5 节，远端原始读数与观察时间 |
| 前提 | 新写的验收计划、远端脚本、检查脚本、比较及反例输出 | 第 3、5、6 节，检查方法和控制结果 |
| 背景 | C01 交接相关段、C02 开训报告摘要、C03 摸底报告相关段、C05–C06 负责人原话、C19 把关记录的修订段 | 第 1 节，派发理由及修订 |
| 工具 | research-core、ENVIRONMENT、SSH 包装器、reviewer_tools README、本会话 Codex rollout 和扫描脚本 | 第 1、2、7 节，规则和证据来源 |

应有却不存在的文件没有在采集结果中出现。A3 的引文验收输出因停步尚未生成。未读范围包括派发乙部正文、C16 对象计数结果原文件、任何受保护文件及数据内容。本报告不重新核定 C16 的数值。

## 7. 破坏性命令扫描与范围记录

[Codex 工具调用扫描原样附件](records/cl665_r4_20261127/CODEX_SCOPE_SCAN.txt)。它从本会话用户派发消息开始，覆盖 Codex rollout 第 354–508 行及其中 20 个父层工具调用。第 494 行是停步所涉检索，第 499 行是工具结果。扫描后另有查看扫描附件、生成本报告及报告级本机校验。无子代理 [C03]。

人工补齐父层扫描未展开的调用。远端只有 #158，SSH 包装器在本机新建该回执目录的 request、stdout、stderr、meta 并追加自己的索引。另有补丁创建本次记录脚本和报告，以及在冻结前修改本会话的两个未交付草稿。脚本以排他创建写入采集脚本和反例，PowerShell 以 `-NoClobber` 落盘检查输出及扫描记录。已交付文件或冻结后检查脚本的改写、删除、移动和向训练进程发信号均为 0 处。远端脚本的 `>/dev/null` 式丢弃、Shell 语法与说明中的相关字样不构成文件删除、覆盖或进程操作。本次未启动训练、未更改运行中环境 [C03] [C05]。

```claims
C01 | sha | cl667_cl665_revisions_and_two_dispatches/DISPATCH_CL665_142_READONLY_CHECKS_AND_SCOPE_RECORD_r4.md | 8c6f68b5114d620079d93aaf905c3ace40634d85d707f5b699c8973459c9f536
C02 | line | cl667_cl665_revisions_and_two_dispatches/CLAIMS_DISPATCH_CL665_142_READONLY_CHECKS_AND_SCOPE_RECORD_r4.txt | 25 | contains "RESULT: PASS"
C03 | line | cl471_wayformer_training/records/cl665_r4_20261127/CODEX_SCOPE_SCAN.txt | 2 | contains "User marker line 354; snapshot through line 508; tool calls 20"
C04 | sha | cl471_wayformer_training/remote/ssh142_log/0158_10.2.15.142/stdout.txt | d8c5a0b7061831b3e58ef221fe60ee385c2e6a271fce4ce15b08f95717b99ecb
C05 | sha | cl471_wayformer_training/records/cl665_r4_20261127/probe_142_v2.sh | d325220d2c9dacded3f24a0eb941ea21f2cc93e7b15fafc399f6115271cc8e29
C06 | output | cl471_wayformer_training/remote/ssh142_log/0158_10.2.15.142/meta.json | regex "rc": 0 | exactly 1
C07 | output | cl471_wayformer_training/records/cl665_r4_20261127/A1_A2_A4_compare.txt | regex A1 matches=38 differences=1 | exactly 1
C08 | output | cl471_wayformer_training/records/cl665_r4_20261127/A1_A2_controls.txt | regex DIFFERENT | exactly 2
C09 | output | cl471_wayformer_training/records/cl665_r4_20261127/A4_controls.txt | regex observed=1 expected=2 | exactly 1
C10 | sha | cl471_wayformer_training/records/cl665_r4_20261127/ACCEPTANCE_PLAN.md | 20acf50c8de1b5b66d28e3007c7ef896267001994de37cd9b7c74cb8730145a8
C11 | sha | cl471_wayformer_training/records/cl665_r4_20261127/check.py | 8e23e0bb0fbb638d945e738aabd2b63033b82ca248a1d0d90f5933801621da33
```
