# 正式网格执行链：缺口与设计（v2）

**状态：** 设计。只是实现计划，不授权任何服务器动作，也不修改合同或预注册。实现完成后在服务器上测试，再由用户转交 Codex 复审。每个批次、每个服务器动作照旧单独批准。

- **v2 的修订来源：** Codex 复审第 4、5 项，以及用户授权的决定 `DELEGATED_DECISIONS_V1.md`（D3–D6）。
- **v1：** `FORMAL_GRID_CHAIN_DESIGN_V1.md`（`e7d43629…`），保留作为历史。

## 一、需要执行的作业（按 D6 的顺序）

| 阶段 | 作业 | 条数 | 依赖 |
|---|---|---|---|
| E | 工程覆盖（D3，L 路线；Q 路线分两段） | 21 | U 已定；正式实现已冻结 |
| C2 | codec-2 训练（seed 2，规格同 codec-1） | 1 | 单独 action；与其他批次串行 |
| G-full | full：主两臂 3 LR × 3 种子，加 joint 3 条 | 21 | E 通过 |
| G-ego_only | ego_only：同上 | 21 | G-full 验收完毕 |
| G-ego_map | ego_map：同上 | 21 | G-ego_only 验收完毕 |
| G-c2 | codec-2 output_only：3 q × 3 种子，使用 codec-1 为该 q 选出的学习率 | 9 | C2 完成；三个 q 的选择都已锁定 |

**为什么串行：** 执行驱动 v13 拒绝同时存在其他活跃占用（第 667–673 行），codec-2 训练不能与 q 批次并行。

**批次时间窗不保证跑完：** 每条硬上限 6 h，每批时间窗 72 h。21 条串行的最坏情况是 126 h，超过窗口。准入规则按实际显存逐条放行，到窗口截止时还没开始的 run 记为 NOT_STARTED_DEADLINE，必须在下一批中按原身份重新安排。重新安排的规则要在开跑前登记。

## 二、缺口与改动（v1 的 C1–C9，加上复审第 4 项补充的部分）

**C1 正式入口（formal entry v1）与 boundary v16：**
- 新增正式入口，取代诊断入口 `formal_diag_calibration_run_v1`：
  - 走 `formal_gate`，purpose 为 `formal_D0_V0_training`，要求 10 个 S6 项为 FROZEN；
  - U 取冻结值。
- boundary v16：
  - 学习率白名单读冻结网格，取代第 234–237 行的写死值，并按修订后的登记值核对；
  - 允许 codec-2；
  - 要求 attention 与冻结值一致；
  - 逐项核验 10 个 FROZEN 项的 value 内容（v15 只检查状态）。
- codec 引用检查：
  - codec-1 按已登记的复用决定（五个条件）认可 A4 codec-1。现有的 `check_codec` 要求 `calibration_pilot` 和 OLD_PREREG，需要正式版本；
  - codec-2：要求正式 provenance，seed 2，`codec_id` 为 codec-2。

**C2 训练器 v7：**
- 学习率由 gate 传入，必须属于冻结网格（取代第 476 行的写死值）；
- **attention 必须显式传入**（standard 或 qk_rms）。trainer v6 的 `resolve_variant` 在没有诊断 variant 时会回到 standard（第 97–101 行，复审第 4 项），正式的 Q 不能依赖这条路径；
- 诊断 variant 只保留给诊断用途；
- 训练数学不变：在服务器上用同一种子做 v6 与 v7 的短跑，要求逐位一致（raw、output_only，standard）。

**C3 joint_original 的端到端支持：**
- artifacts v7 认识 joint，验收也认识 joint；
- joint 的 codec 检查：codec-1 冻结，梯度为 None；
- 服务器上用合成数据测一遍，再做一次真实短跑。

**C4 调度器 stage v18（formal_grid）：**
- run 集合来自冻结的批次清单（任意条数，上限 21），不再写死 18 条；
- 开跑前对每条做 formal gate，任何一条不过，整批都不开；
- 顺序按清单（D6：学习率从高到低，同一种子的两臂相邻，joint 在后）；
- **失败暂停（D4 (c)）：** 任一 run 出现数值失败（exit 2，训练已开始）后，不再准入新的 run；已在运行的 run 跑完；批次以 `PAUSED_AFTER_FAILURE` 结束并报告。
- **并行上限按批次给定：** E 为 2；正式批次只有在 E 验证通过后才为 2，否则为 1。准入余量保持"上限 + 2,048 MiB"。

**C5 common v24（计划与策略投影，复审第 4 项）：**
- common v23 写死了这些内容：诊断 entry、阶段 `diag_batch`、18 条 full run 的 `RUN_GRID`、H=19,200、请求标记（`diagnostic_observation`、`a4_designated` 等）以及产物范围（第 101–127、342–380、448–469 行）。
- common v24 需要按批次清单参数化：
  - 阶段名（`eng_batch`、`formal_grid`）；
  - entry；
  - run 集合（q、head、学习率、种子、codec）；
  - U；
  - 请求字段：正式 run 为 `not_confirmatory=false`；批次 E 为工程用途；
  - 存储与回传配额。
- gate、runner、executor 跟着升版本，绑定新的 common。

**C6 codec-2 的生产与验收：**
- `formal_codec_train_v2` 把 `codec_id` 写死为 codec-1、seed 写死为 1（第 81 行），需要 v3：codec_id 与 seed 来自请求，并按登记校验（codec-2 对应 seed 2）。
- 训练与选择规则不变：最多 400 epoch，按 V0 重建 ADE 选模，D0 归一化。
- 产物验收：provenance、checkpoint SHA，以及 V0 重建误差与 codec-1 的对比报告（D7 的质量核对）。

**C7 回传与存储（复审第 5 项）：**
- **存储：** 按现有写入配额，21 条加批次元数据约 10,101 MiB，在每批 10 GiB 以内。磁盘剩余 6.2 TB。
- **回传白名单：**
  - completion、provenance 摘要、V0 曲线；
  - 失败时的失败记录、重缩放日志；
  - 记录器的 steps/diagnostics：D5 要求取回本地，按批分开回传，单个文件 320 MiB 上限保持不变。
- **回传上限要逐项核算，不能只凭估计：**
  - 21 条的 steps 加 diagnostics 约 21 × 27 MB ≈ 570 MB 原始数据，gzip 之后约为其 1/4–1/3，再经 base64 放大 4/3；
  - 实现时按真实封套、失败文件的最坏情况算出确切上限，必要时把记录器文件拆成第二次只读回传；
  - 这些都写进计划并经复审。
- **checkpoint 引用（2a/2b）：** 每个学习率的最佳 V0 checkpoint 留在服务器上，readback 回传它的 SHA 与路径，写入台账，供 G1 之后的 B 评分使用（B 评分不在本设计范围内）。
- **不删除远端数据（D5）。**

**C8 学习率选择工具：**
- 按登记规则：对每个 (q, head, codec)，取三个种子 V0 均值最低的学习率；
- 按 D4 的严格读法：有种子失败的学习率不可选；均值并列时取较低的学习率；
- 必需作业有任何失败，就输出 `C1_INDETERMINATE_BY_FAILED_REQUIRED_JOB`，并列出缺失项。

**C9 写入包：**
- 包括第 2 步修订、S6 冻结（10 项，逐项列出 value 并核验其内容）、必需作业清单、均值并列与失败暂停规则、批次 E 的定义；
- 走 prepared → committed → verify 流程，经复审后由用户确认一次，再写入。

## 三、端到端测试（全部在服务器上运行）

1. trainer v7 与 v6 同种子短跑逐位一致（raw、output_only）；Q 的显式 attention 确实生效（与 standard 不同，与诊断 Q 一致）。
2. joint：合成数据加真实短跑，通过 artifacts v7 和验收。
3. codec v3：codec-2 短跑（少量 epoch，测试模式），通过产物验收；codec-1 的身份不受影响。
4. stage v18：
   - 沿用 stage v17 的 9 项测试，改为参数化的 run 集合；
   - 新增：一条 gate 不过就整批不开；21 条上限；并行上限；失败后暂停；窗口截止时记为 NOT_STARTED_DEADLINE。
5. boundary v16：新网格的接受与拒绝；10 个 value 的核验；codec-2 检查；attention 一致性。
6. 验收 v15：joint 的 COMPLETE；正式 provenance 的 authorization_key；按批次清单的 run 集合；记录器文件分开回传时的 SHA 绑定。
7. **walk：** 用真实入口和策略副本，从 upload 走到 launch 再到 readback，一直走到 SSH 边界（沿用 `review-walk-real-entry` 的做法），先在批次 E 的清单上走一遍。

## 四、实现顺序

C2 → C3 → C1 → C6 → C5 → C4 → C7 → C8 → C9。每一步都配测试。完成后把整个链路和 walk 证据一起送复审。批次 E 是第一个用到这条链的批次。
