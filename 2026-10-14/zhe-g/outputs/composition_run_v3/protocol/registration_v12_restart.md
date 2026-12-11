# 第十二版：composition_run_v2 停止记录与 v3 重启（只改工程，不改统计）

日期：2026-10-15（Asia/Shanghai）。本版是第十一版的增量修订。前版原件与哈希保留，不删除、不改写：
- 第十一版：b530f1a423540422bcada9e363b39e903cfeccf8669e1ca6ebc631ff920c1ac3；
- v2 执行提示词：d508b024362df3b309c02becdf4c3a5217db04459ba93b88a516aba581faa878；
- v2 运行包 MANIFEST.sha256：a44178ff…22a8（24 个文件）。

第九至十一版的定义、判据、估计量、披露与历史失败记录继续有效；冲突处以本版为准。

## 1. 停止经过

- **时间。** 2026-10-15 00:41:35（UTC 2026-10-14T16:41:35Z），composition_run_v2 的驱动停在 verify_SF_main（rc=1），启动后约 35 秒。
- **停止前通过的阶段。** env_pre、snapshot_before、tests（17 项 OK）、四份 prepare、freeze。v2 的 FREEZE.json SHA256 为 f9cd3cd0e9dbf1d10b23fbbdf4accca7b4e740db0869205241d751daa3b101c9。
- **核验进度。**
  - 第 1 个窗口：基线与 H 逐位相同，逐对结构核对通过，5 对 × 2 侧 × 2 次重复一致。
  - 第 2 个窗口：基线前向之后，逐对结构核对报 `KeyError: '/root/autodl-tmp/data_size_learning_curve_v1/data/SF/2a6a3d74929654d0__0/native.npz'`。
- **消耗。**
  - 核验前向按代码路径推算为 22 次（基线 2、重复 20），以 v2 的 ledger_attempts 记录为准；正式前向 0 次。
  - 没有写出核验结果文件，没有记录、汇总或查看任何 J、ΔB、ρ 或收益数值。
- **服务器状态。** 无残留进程，GPU 空闲，verify/ 与 formal/ 为空。

## 2. 原因

- **出错的假设。** forward.py r2 用 H 的 inputs_manifest.json 核对 donor 窗口的输入哈希。这份清单只列 H 的目标窗口（SF 474、WF 459，即 N > K 的窗口）。
- **实际情况。** G 的 donor 来自全部 994 个开发窗口，包括 N ≤ K 的窗口。四份中不在 H 清单里的 donor 窗口数：

  | 份 | donor 窗口 | 不在 H 清单 |
  |---|---:|---:|
  | SF 主 | 261 | 60 |
  | SF 互换 | 245 | 58 |
  | WF 主 | 255 | 65 |
  | WF 互换 | 234 | 54 |

- **性质。** 这是审查（review_r1）漏掉的代码假设：审查没有核对 donor 窗口是否都在 H 清单内，本机也无法运行 forward.py。数据、匹配和统计设计都没有问题。

## 3. 修订内容（r3）

1. **donor 哈希来源。** 改用 matching_subset_v1 生成 G 时记录的读取清单 work/read_SF.json 与 work/read_WF.json。每份覆盖 994 个窗口的 native.npz 与 complete.json。
   - 按哈希绑定：SF 843672bd80c04dcf86196dc2b326394cb70b1bb312492e8d8c81890872da7f7a，WF 84c260c5a610635105768b68cc5daa78c12edd7b504a1c3e26902d3f769d4037。
   - 两文件都列在 matching_subset_v1/SHA256SUMS 中；本机回拷核验为 ALL_MATCH。
2. **两份清单互相核对。** 两份都列出的文件，哈希须一致。本机用真实清单核对：SF 2,891 个重叠路径、WF 1,913 个，0 处不一致。
3. **tokens 也核对哈希。** donor 与目标窗口的 complete.json 都核对哈希。
4. **前向前的覆盖核对。** 任何前向之前，先确认本份要读的每个文件都在清单内：
   - 目标窗口：native.npz、gains.npz、complete.json 在 H 清单内，且窗口在 H 动作映射内；
   - donor 窗口：native.npz、complete.json 在 G 读取清单内。
5. **CPU 预演（dryrun）。**
   - 冻结之前，对四份的每一对动作执行与核验、正式相同的断言：输入哈希、身份、H 映射、sidecar、G 约束、张量组装。
   - 不加载模型，不前向。
   - 四份全部通过、且预演所用代码与冻结代码哈希相同，才进行冻结。
6. **新根目录。** /root/autodl-tmp/composition_run_v3。
   - composition_run_v2 原样保留，作为本次偏离的记录，只读。
   - v2 目录纳入前后快照。冻结时记录 v3 与 v2 冻结文件的异同（只记录，不作门槛）。

## 4. 不变的部分

- **统计设计。** 第九至十一版的匹配、判据、估计量、权重与诊断规则全部不变。
- **自助抽样。** SeedSequence(20261014)：主分析流为 (模型, 0/1)，互换为 (模型, 2/3)。
- **计数。** 核验 1,587、正式 225,367，合计 226,954。
- **分析代码。** analysis_code_r2 逐字节不变：analyze.py 3648a490…、cstats.py ce97b34b…、test_analysis.py 656b3009…。
- **prepare。** 在 v3 重新生成。冻结时记录自助抽样表是否与 v2 逐值相同（只记录）。
- **前向路径。** 模型、批大小 1、确定性设置与度量都不变。r3 只改输入哈希的来源，并增加核对与预演。

## 5. 账目

- v3 的最终账仍须为 226,954。
- v2 的核验前向在 v3 的 LEDGER.json 中单列（composition_run_v2_stopped），计入"含 v2 的累计账"，不计入 v3 的最终账。

## 6. 运行前的本机演练

- **模拟目录树。** 用真实 G 表、H 动作映射（含 H 窗口的真实 tokens 与组）建立模拟目录树，跑完 r3 驱动的全部 CPU 阶段：
  - 测试 17 项 OK；
  - 四份 prepare；
  - 四份预演全部通过：SF 主 28,458 对、SF 互换 27,972 对、WF 主 28,804 对、WF 互换 27,056 对；
  - 冻结。
  - 之后停在 verify_SF_main（模拟环境没有模型），符合预期。
- **建树时的实数据断言。** 以下各项全部一致：
  - 目标窗口的真实 tokens 与 pairs 的 o/i token；
  - H 内 donor 窗口的真实 tokens 与 d_token；
  - 跨模型、跨分工的 recording；
  - 同一 agent 的类型与 sidecar 值。
- **真实清单覆盖核对。** 四份全部通过。
- **负面测试。**
  - 按 v2 的假设只用 H 清单：覆盖核对在任何前向之前报错。
  - 篡改一个 H 外的 donor 文件：预演报 donor input changed。
- **局限。** 本机没有真实的 native.npz。donor 的类型位、sidecar 位值、有效帧等实数据断言，要到服务器预演才第一次全量执行；预演在冻结和任何 GPU 工作之前。
