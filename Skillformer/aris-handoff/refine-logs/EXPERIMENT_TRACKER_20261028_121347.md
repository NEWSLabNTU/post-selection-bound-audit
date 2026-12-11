# EXPERIMENT_TRACKER

合同：SF-OBS-BOUNDARY-20261026-v1。更新时间：2026-10-28。

状态含义：`DOCUMENTED` 仅文档已完成；`NOT_STARTED` 尚未实施；`PRECONDITION_BLOCKED` 前提缺失；`RUNNING` 有真实任务；`FAILED` 有真实失败；`VERIFIED` 产物通过检查。claim verdict 另列，不能用正结果替代完成条件。

| 项目 | 依赖 | 状态 | 现有证据 / 下一项 |
|---|---|---|---|
| 合同转换 | 原 ResearchStudio 提案 | DOCUMENTED | core 冻结；数值参数待测试前登记 |
| ARIS 静态审计 | 固定提交 | DOCUMENTED | 原始上游 F01/F02 与其余风险保留在审计报告 |
| ARIS queue 项目本地加固 | 用户允许安装并开始下一步 | VERIFIED | F01/F02 本地修复；22 项聚焦测试、49 项相关回归及 selftest02 通过；生产仍关闭 |
| 本地工程只读盘点 | 用户提供路径 | DOCUMENTED | 内层工程、dirty 状态、数据和权重已识别 |
| mini 初始运行检查 | 用户补充本机 pilot 授权 | VERIFIED | 32 条记录、17 个父日志、冻结 VAE 推理/latent 梯度检查通过；非 S1–S9 结果 |
| ARIS 安装后 mini 预检 | queue 自检通过 | VERIFIED | 同一固定前 32 条，8.27 秒；`confirmation_eligible=false`，未增加正式证据 |
| P0 本机证据冻结 | 用户继续授权 P0 | VERIFIED | 2089 项 source snapshot、19 项资产、环境、历史接触和预算账本通过检查 |
| P0 实验室入口与登记数据边界 | 本机冻结、用户提供服务器事实 | VERIFIED_WITH_LIMITS | SSH 入口、1×RTX 5090、6,887 DB/710 recording allowlist 与 split 登记哈希/路径/大小通过核验；无显式写或解压命令，偶发文件系统效应未测量 |
| P0 候选角色容量提案 | 数据边界、历史排除交叉 | DOCUMENTED | 推荐 train-side 356 recording/94 vehicle-day，V0 候选 133/36；只是提案，未冻结角色 |
| P0 schema-only DB 预检 | 候选路径、登记哈希、跨项目门禁 | VERIFIED_WITH_LIMITS | 用户明确批准后只执行一次，4.4 秒、退出码 0；12 个普通表，registration/role 校验通过。DB inode/size/mtime/ctime 未变、无 sidecar；DB atime 因 relatime 更新一次，CSV atime 未变；后续服务器动作重新上锁 |
| X-only 时间线预检阶段 A（pilot） | 候选池、复审、用户单次批准 | VERIFIED_WITH_LIMITS | 2026-10-28 执行一次，退出码 0，3.3 s，校验 VALID。4 条 recording / 44 分片；暂定有效 anchor 1,778/2,138；读盘 42.2 MB，`write_bytes` 0，44 个 DB 的 atime 更新。元数据按登记规则只有 1/4 核验通过（`log.location` 在三个城市写的是地图名），规则修订待用户批准；阶段 B 未授权，服务器动作已重新上锁 |
| X-only 时间线预检阶段 B（489 条，4 批） | 阶段 A、元数据规则修订批准、复审、逐批批准 | VERIFIED_WITH_LIMITS | 四批都按单次批准各执行一次（2026-10-28 09:48–10:02），退出码均为 0，单批校验均 VALID，`--coverage 4` 也 VALID。结果：489 条 / 130 个 vehicle-day / 4,676 个分片；元数据 489/489 通过；段数全部等于分片数；暂定有效 anchor 224,041/269,343（储备池 145,900，V0 78,141）。读盘 4.47 GiB，探针合计 5.4 min，`write_bytes` 0。暂定计数用 lidar 时间戳代替位姿间隔。服务器动作已重新上锁，没有剩余授权 |
| B4 角色分配（本地提案） | 阶段 B 覆盖检查通过、已登记的 B4 规则 | DOCUMENTED（PROPOSED_NOT_FROZEN） | 2026-10-28 本地生成 `../runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run02/`：D0 195/48 天，V0 133/36，A 63/18，B 98/28；暂定窗口 D0 75,984、V0 78,141、A 27,519、B 42,397；B ≥ 80，不需要释放 `test`。复审 029 PASS（独立复算一致）。20 条本地 mini 父日志被分配（D0 11、A 7、B 2），冻结前需要完整历史审计；未冻结 |
| P0 来源/环境/预算 | 本机及登记子集冻结、四角色/资产/预算核验 | PRECONDITION_BLOCKED | 100 条全角色排除和 17 条额外 B 排除均位于 train pool；四角色、旧资产 provenance、正式预算仍缺失；GPU 探测时忙 |
| S1 四角色与记录 | P0 | PRECONDITION_BLOCKED | 本地身份/窗口/排除接口与 mini 只读适配层已实现，Windows+WSL 28/28 测试通过，fresh reviewer 通过本地工程 patch gate；正式 D0/V0/A/B 清单、证据来源认证及 2 秒 history 参数登记仍缺失，`formal_ready=false` |
| S2 观测/嵌套 cell | S1 | PRECONDITION_BLOCKED | 本地三 q 擦除、attention 关闭、E→M→N 拟合及冻结 assignment 已实现；Windows/WSL 21/21 测试、真实 EarlyFusion CPU 7/7 smoke、fresh reviewer patch gate PASS。正式 S1/D0 与 K_E/K_M/K_N/n_min 未冻结，故不记正式完成 |
| S3 a/b/s/u | S2、合格 codec | PRECONDITION_BLOCKED | A-only 的 a/b/s/u、V/R、b-a、posterior/identity cache 与严格 JSON export 已实现；Windows/WSL 14/14 测试和 fresh reviewer patch gate PASS。正式 A、codec provenance 与数值配置尚未认证 |
| S4 p/v/native solver | S2、合格 codec | PRECONDITION_BLOCKED | p/v/native 多起点、Adam/L-BFGS、全轨迹/失败账本与 decoder 冻结已实现；Windows/WSL 15/15 测试、现有冻结 VAE CPU smoke 和 fresh reviewer patch gate PASS。正式 A/codec、V0 solver 选择和预算未冻结 |
| S6 q×head 训练 | S2、预算、D0/V0 | PRECONDITION_BLOCKED | 三 q×三 head 隔离训练接口、统一 mean SmoothL1、V0 记录加权 ADE 选模、显式 seed/预算/失败账本已实现；Windows/WSL 11/11 测试、真实 Wayformer 组件的 CPU 合成 9/9 一步 sanity、fresh reviewer patch gate PASS。正式 D0/V0、codec provenance、网格与预算未冻结，故不记正式完成 |
| G1 B 开启前冻结 | S1–S4、S6 选择、统计方案 | PRECONDITION_BLOCKED | 2026-10-27 readiness audit：14 项条件 1 满足/3 部分/10 未满足，preregistration 25 项中 21 项为 null；未写 freeze_record，未开 B。见 `../runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_READINESS_GAP_REPORT.md`；决策已批准并登记，当前为 preregistration v4_20261027_232507（尚无 FROZEN 项）；G1 冻结校验器报告 G1_NOT_READY（32 项未冻结） |
| S5 B cell 评分 | G1 | PRECONDITION_BLOCKED | 本地工程实现 `s5_cell_scoring` 完成：Windows/WSL 18/18；formal 与角色 B 在代码中锁定。没有本线 B 评分 |
| S7 native 配对投影 | G1、S4、S6 | PRECONDITION_BLOCKED | 本地工程 runner 与“先冻结、后读目标”的评分 `s7_native_projection` 完成：12/12；formal 锁定。没有本线配对结果 |
| S8 统计汇总 | S5、S7、S6 | PRECONDITION_BLOCKED | 本地工程报告 `s8_report`（记录加权、父日志 bootstrap、完整性门禁）完成：16/16；formal 锁定，不做主张判定。无主结果 |
| S9 C1/C2 判定 | S8 | NOT_STARTED | 两主张目前均未经检验 |

生产 job 表在 P0 后按实际网格展开，每行至少含：run_id、protocol_version、q、head、seed、codec_id、trial、依赖、数据清单、有效配置、命令、环境、资源上限、起止时间、退出码、产物、完整性检查、失败原因。不得填入虚构 job、耗时或结果。

实际 smoke run：`run_20261026_smoke01`，退出码 0，9.02 秒，见 `../pilot/run_20261026_smoke01/report.json` 与 exposure_ledger.json。它未训练 native head，未构造六动作/四角色、未运行 S4 多起点投影，也未验证三种观测擦除；因此这些条目保持 NOT_STARTED。

ARIS queue 工程自检：`run_20261026_queue_selftest01` 因 WSL `/run/screen` 权限失败且安全退出；修复为私有 socket 后，`run_20261026_queue_selftest02` 命令/validator 均退出 0、状态 completed、无残留进程。安装后 mini 预检 `run_20261026_aris_preflight01` 对同一固定前 32 条再次通过，8.27 秒；该重复预检不把这些数据恢复成未观察数据，也不改变任何 S1–S9 状态。详见 `../audit/ARIS_QUEUE_HARDENING_20261026.md`。

P0 本机冻结见 `../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/`：HEAD 与实际 dirty 内容分别绑定，mini 文件名身份仅标为未验证候选；历史 100 父日志禁用于全部四角色，pilot 17 父日志禁作未观察 B，已反序列化 cache 整体不得包装成未观察 B。P0 overall 保持 PRECONDITION_BLOCKED，原因见 `P0_GAP_REPORT.md`。

实验室只读核验同见该 `preflight/`：既有提取集与登记 allowlist 精确一致，confirmation/sealed20 零交叉；100+17 个已知历史暴露都落在原 train pool，不能直接沿用该 pool 开跑。RTX 5090 探测时被其它进程占用，且正式预算未登记。ARIS 下一动作锁定为本地候选容量与四角色分配提案，不允许新增解压、服务器写入、部署或 GPU 作业。

用户再次明确跨项目零干扰：任何服务器 DB/schema 打开、cache-capable nuPlan/map 初始化、环境安装、数据复制/移动/解压、部署、后台进程、重 I/O 或 GPU 作业都必须事前单独说明并取得同意，不能先斩后奏。当前仅允许本地审查与规划。

fresh same-family reviewer 对远端探针给出 `NO-GO for reuse / GO-WITH-NITS for local-only planning`。六份已执行源码已按字节与 SHA256 归档到 `../audit/executed-probes/20261026/`，原工具入口立即失败；未来替代探针必须另写、限界、复审并事前获批。

替代的 `lab_schema_only_probe_v2.py` 在 11 项本地测试和 fresh same-family provisional `GO-WITH-NITS` 后，由用户明确批准执行一次。结果为 12 个普通表、schema hash `592a7ce21897a837d3c3b70bd61e37c4c80278f260a1c3ccd53d30d1c3613832`，精确成员属于 `development_v2_full` 且不属于 confirmation/sealed20。立即复查确认 DB inode/size/mtime/ctime 不变、CSV atime 不变、无 journal/WAL/SHM；DB atime 在 `relatime` 下更新一次，page-cache 接触无事前基线不能精确归因。没有执行 cache drop，以免反向干扰另一主线。后续服务器动作重新需要单独批准，本线回到本地实现。

本地 S1 工程 patch gate：新增 `implementation/s1_interface_protocol/` 与 project overlay，不读取服务器、不启动 GPU。接口拒绝 outcome/future/label、未知字段、嵌套 identifier、冲突时间戳、非冻结 formal horizon、非法路径和未绑定排除输入；mini 暴露账本仅输出 identity metadata，明确 `confirmation_eligible=false`、`unseen_b_eligible=false`、`METADATA_EXTRACTED_UNVERIFIED`。32 条/17 父 recording 中完整枚举出 7 对重叠窗口，不做静默删除。最终 28 项测试在 Windows 与 WSL wayformer 环境均通过；fresh same-family reviewer 给出本地工程 patch gate `PASS`。正式 S1 仍因外部证据认证、四角色冻结和 history 参数登记而保持 `PRECONDITION_BLOCKED`。

本地 S2 工程 patch gate：新增 `implementation/s2_observations/`。三种 q 将不可见组件从 attention token 轴移除；邻车数值 track identity 列在分组和编码前中和，ego 同列加速度保留；显式 mask 仅接受原生可安全表达的整行/整元素有效性，部分有效输入 fail closed。E→M→N 仅在输入特征上拟合，冻结 assignment 复用 D0 normalizer/centers，不在后续角色重拟合。Windows 与 WSL 各 21 项测试通过；真实 `Wayformer.utils.EarlyFusion` 的 CPU smoke 7/7 通过，未使用 GPU。fresh same-family reviewer 对稳定哈希给出本地工程 patch gate `PASS`。正式 S2 仍依赖正式 S1/D0 和测试前登记的 K/n_min。

本地 S3 工程 patch gate：新增 `implementation/s3_actions/`。仅接受角色 A；按记录等权拟合 a/b/s/u，V/R 使用 `||·||²_F/H` 平方米定义，并保留 b-a、逐记录 posterior means 与完整身份账本。几何中位数使用重合点修正 Weiszfeld 与 subgradient 检查，偶数共线非唯一、重复点、不收敛均显式记录；低占用记录保留在结构化排除账本。Windows 与 WSL 各 14 项测试通过，fresh same-family reviewer 给出本地工程 patch gate `PASS`。正式 S3 仍依赖认证 A、冻结 codec 与登记的 solver controls。

本地 S4 工程 patch gate：新增 `implementation/s4_projection/`。cell 起点严格为 `n_c+R+2`，native 起点严格由 `mu(raw)`、A 全局 posterior mean 与 R 个登记 Gaussian 构成；去重保留请求到唯一 start 的完整映射。p 使用平方 Frobenius/H，v 直接使用 A 样本平均 ADE，native 强制平方目标。每个 Adam/L-BFGS 外层与 closure 访问点均记录 latent/objective/gradient，选择全过程最好已达点而非仅最终点；单点/全点失败均返回可序列化 blocked 账本。Windows 与 WSL 各 15 项测试通过，现有冻结 VAE 的 CPU smoke 通过且参数未改变；fresh same-family reviewer 给出本地工程 patch gate `PASS`。正式 S4 仍依赖认证 A/codec 与 V0 上冻结 solver 配置。

G1 readiness audit（2026-10-27，本地只读，`[local-only]`，未调用 reviewer）：核心合同哈希与封存一致，S1–S4/S6 工程源码 Windows/WSL 逐文件一致，不重复已完成工作。G1 判定为 `G1_NOT_READY / PRECONDITION_BLOCKED`。只有 core v1 满足；历史接触、必需模块和“预测不依赖 B 未来”三项仅部分满足；四角色、common population、q 对比/多重比较、seed/codec/网格、solver、统计、预算、来源和 freeze record 均未满足。新发现的问题：P0 源码快照早于 S1–S6，已过期；封存未覆盖 `implementation/` 与 `runs/*/s2,s4,s6`；S1/S3 review 未绑定哈希；S6 `mode="formal"` 缺少授权门禁；S5/S7/S8 代码不存在；preregistration schema 缺少 history 长度、cross-fitting、S5 符号约定、FLOPs 记账和 B 开放方式等字段。G1 位于正式 S2–S4/S6 之后，需要单独服务器批准、用户决定、正式训练授权和预算，不能靠本地工作通过。报告与 JSON 见 `../runs/SF-OBS-BOUNDARY-20261026-v1/g1/`。


S5/S7/S8 本地工程实现与 S6 formal 门禁（2026-10-27，ARIS Phase 2 → 2.5 → 3）：新增 `implementation/s5_cell_scoring/`、`s7_native_projection/`、`s8_report/`，overlay 增加 `analysis/report_interface_boundary.py` 与 `analysis/native_projection.py`，`analysis/interface_protocol.py` 增加 `evaluate_cell_arms` 导出。S6 `mode="formal"` 现在要求执行政策授权、正式预算、preregistration 中 S6 相关项非空、角色 manifest SHA-256 和 latent head 的 codec 来源，否则 fail closed；在当前 policy/preregistration 下已实测被阻断。Windows 与 WSL 各 140/140 测试通过（S1 28、S2 21、S3 14、S4 15、S5 18、S6 16、S7 12、S8 16）。

Phase 2.5 由 Claude Code fresh subagent 执行（Codex reviewer 在本宿主不可用，按 ARIS 清单手工执行；same-family provisional）：016 `BLOCK`（S8 会把空配对、空单元和被阻断的 S5 标为完整）→ 修复后 017 `PASS` → 018 post-PASS 小修 `PASS` → 019 sanity 控制参数 `PASS`。trace 见 `../../.aris/traces/experiment-bridge/2026-10-27_run02/`。

Phase 3 合成 sanity（CPU，现有未认证 VAE，随机 latent 解码的合成轨迹，不读 nuPlan/cache/B）：
- `run_20261027_s5s7s8_chain_sanity01` 为 `ENGINEERING_CHECK_FAILED`（退出码 2，31 s）。25 步 L-BFGS、容差 1e-9/1e-6 时，所有 p/v 和 native 投影都停在迭代上限，几何中位数部分未收敛。S5 记 0 条、S8 判证据不完整，fail closed 按设计生效；该失败记录保留。
- `run_20261027_s5s7s8_chain_sanity02` 改用显式、未登记的工程控制参数（150 步，1e-7/1e-4，中位数 1e-7/20000），为 `ENGINEERING_COMPLETE`（退出码 0，102 s），13/13 检查通过。S5 记 30 条，cell2 的 p 未收敛，其 10 条记录被计数排除；native 有 3 条未收敛；实际导入的模块哈希等于复审版本。
- 合成数值不是研究证据。这些容差不是 V0 上冻结的 solver 设置。

验证记录：`../runs/SF-OBS-BOUNDARY-20261026-v1/s5_s7_s8/s5_s7_s8_local_engineering_verification.json`。G1 待办新增：
- 登记 G 分位规则；
- 冻结共同记录清单；
- S6 预注册检查从“非空”收紧为“冻结且相等”；
- S4 拒绝角色 B，正式 S7 需要单独的角色设计；
- solver 容差须在 V0 上冻结；
- trace 存储量须计入预算（run02 为 83 MB）。

G1 用户决策表（2026-10-27）：`../runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_WORKSHEET.md` 共 A–H 八组 38 项，分别对应授权与资源、数据角色、codec、S6 训练、cell/S5、solver、统计和 B 开放。表中只列选项、相关事实和合同约束，决定栏全部空白；执行者没有代填，`preregistration.json` 未改动。用户填写后，按依据和日期生成新的带时间戳 preregistration 版本；需证据的项先登记规则。

G1 决策批准与登记（2026-10-27 22:49）：
- 用户批准修正后的 `G1_DECISION_PROPOSAL`，明确包含 B4 固定比例、稳健性 codec 和 D2 敏感性分析。批准记录：`../runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_DECISION_APPROVAL_20261027_224952.json`。
- 新版 preregistration 为 `../config/preregistration_20261027_224952.json`（sha256 `eba10ac4…`），状态 `RULES_REGISTERED_PREEXECUTION`。原 25 项中，13 项 REGISTERED，9 项 RULE_REGISTERED_VALUES_PENDING_EVIDENCE，1 项 REFRESH_REQUIRED_AT_G1，1 项 PLANNED_PENDING_USER_AUTHORIZATION，1 项 OPEN_UNTIL_G1；另新增 8 项登记。还没有任何项是 FROZEN。
- 锁定核心、数据策略和 P0 记录逐字未变；`execution_policy.json` 未改，正式训练、B 访问和服务器动作仍须逐项单独批准。
- 批准的是计划，不是执行授权；A3 的阶段 1 预算只是计划，需协调实验室时段并另行授权。

登记修订、S6 门禁收紧与 G1 冻结校验器（2026-10-27 23:27）：
- **S6 门禁**：formal 模式现在要求 S6 的 11 个 preregistration 项全部为 `FROZEN`，非空不再算数。
- **G1 冻结校验器**（新增 `implementation/g1_freeze/`）：每个登记项都必须是 FROZEN，且带值、依据和非空、哈希匹配的证据；合同哈希必须一致；两个 B 开关必须为 false；冻结记录不得已存在；至少检查一个本地计划中的 Y_B 路径且该路径不存在。它不写文件、不签署、不解锁。对真实项目运行结果为 `G1_NOT_READY`（32 项未冻结，无其他阻断），退出码 3。
- **测试**：Windows 与 WSL 各 152 项通过。
- **复审**（fresh Claude subagent，same-family provisional）：
  - 020 `BLOCK`：校验器接受了“FROZEN 但无证据”的条目；v2 写的“FROZEN 只在 G1 设置”与已批准顺序矛盾。
  - 修复后 021 `PASS`，v4 措辞修订 022 `PASS`。
- **preregistration 版本**：v2 `eba10ac4…` → v3 `7a69702a…` → v4 `e5196c7e…`（当前）。只修正转写和流程，没有改任何已批准的决定。
- **待用户确认的两处解读**：B4 按 vehicle-day 取最大余数后，按分配键顺序分配；C2 统计量 N 按 G3 在 seed × codec 单元上平均。另外，“FROZEN 须经用户批准的冻结步骤”比合同 §1 更严，可以放宽。
- **验证记录**：`../runs/SF-OBS-BOUNDARY-20261026-v1/g1/g1_registration_and_validator_verification.json`。
- **待办**：
  - S6 值比对与 A4 校准门禁；
  - S4 逐维 Gaussian；
  - S8 冻结共同记录、C1/C2 判定、H_sb、跨 q 汇总、native N；
  - S7 批量化；
  - VAE 重训入口与正式 S6 入口；
  - 队列校验器；
  - X-only 时间线预检方案（准备好后交用户单独审批）。

解读确认与 X-only 时间线预检准备（2026-10-27 23:29 至 2026-10-28 00:31）：
- **登记**：用户确认 B4 分配程序和 C2 统计量 N 的汇总方式，登记为 preregistration v5 `d7019c46…`（确认记录 `../runs/SF-OBS-BOUNDARY-20261026-v1/g1/G1_INTERPRETATION_CONFIRMATION_20261027_232937.json`）。
- **新增工具**：`tools/lab_timeline_probe_v1.py`（阶段 A pilot：每城 1 条，共 4 条 recording）及本地校验器、测试。
  - **读取范围**：探针只读五个哈希固定的登记 CSV，以及 `lidar_pc.timestamp` 和 6 个 `log` 元数据列，由列级 authorizer 强制；读数据前先确认两张表都是普通表。
  - **在内存中完成的检查**：从登记字段推导储备池 356/94 和 V0 133/36；allowlist 全量做文件名归属检查。
  - **窗口与元数据**：窗口按 B5 字面起点计算，并输出段边界；元数据按 devkit 的列语义核验。
- **测试**：Windows 33 项通过（跳过 3 项）；WSL 系统 Python 3.10.12 33 项全部通过。
- **复审**：
  - 023 `BLOCK`：合同里的哈希不是被审版本，另有 8 项非阻断问题；
  - 修复后 024 `PASS`：指出元数据规则比错了列；
  - 025 `PASS`：确认修正。
- **执行合同**：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_PILOT_CONTRACT.md`（= `_20261028_002842`）。待批准命令内置本地哈希门禁（不符时退出码 8，不连服务器）和覆盖保护（退出码 9）。
- **验证记录**：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_probe_local_verification.json`。
- **当时状态**：远端执行未授权，运行目录 `timeline_pilot_run01` 为空。

阶段 A 时间线 pilot 执行（2026-10-28 08:38–08:42）：
- **授权**：用户确认三件事（另一主线运行期间不写这些 DB；可以跑几分钟低优先级读盘；接受第 3 节的网格起点、anchor 身份和暂定计数解读），并批准第 7 节命令仅执行一次。授权先记入 `../config/execution_policy_20261028_083842.json`（sha256 `0b0e5f22…`），执行前按该版本核对。
- **执行**：命令原文执行一次，退出码 0，本地约 5 s，探针 3.3 s；stderr 为空，stdout 99,343 字节（sha256 `ec17efb0…`）。执行后没有做额外的服务器检查。
- **验收**：本地校验器 `--expected-stage pilot --approved-max-read-mib 2048` 返回 VALID，问题为空；候选池 356/94 与 133/36 与登记一致，选样与固定规则一致。
- **结果**（工程证据，不是研究结果）：
  - 4 条 recording、44 个分片、182,520 帧；
  - 每条的段数都等于分片数，即分片内部没有超过 0.15 s 的 lidar 间隔，超限间隔都在分片之间；
  - 2,138 个网格点中 1,778 个有效，以 lidar 时间戳代替位姿间隔，属于暂定计数；
  - 读盘 42.2 MB，rchar 30.0 MB，`write_bytes` 0。
- **元数据（负结果，保留）**：
  - 按登记规则只有 las_vegas 那条通过；
  - 另外三个城市的 `log.location` 写的是 nuPlan 地图名（与 `map_version` 相同），只有这一项不通过；
  - `vehicle_name` 写作 `veh-NN`。
  - 规则没有放宽；修订建议是 location 接受“城市标签或该城市的地图名”，需要用户批准，并以新探针版本、复审和新合同落地。
- **影响**：44 个 DB 的 atime 更新；文件身份没有变化（否则探针会以退出码 2 中止）；登记 CSV 的 atime 没有测量，很可能也更新了；相关页进入了 page cache，没有执行 drop。
- **记录**：
  - `../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_pilot_result.json`
  - `TIMELINE_PILOT_IMPACT_REPORT.md`（均为 `_20261028_084148`）
- **重新上锁**：`../config/execution_policy_20261028_084148.json`（sha256 `83c4bbcc…`），`remote_execution_authorized=false`，`stage_B_authorized=false`。
- **下一项**：用户决定元数据规则修订；之后在本地准备阶段 B（全部 489 条）的探针 v2、读盘与时间预算和合同，复审后再单独审批。

元数据规则修订与阶段 B 准备（2026-10-28 08:56–09:46，未执行）：
- **批准**：用户批准“`log.location` 等于登记的城市标签或该城市的 nuPlan 地图名，其他四项不变”，并要求在本地准备阶段 B，复审后再来问，不要执行。记录：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_METADATA_RULE_REVISION_APPROVAL_20261028_085637.json`。研究合同和 preregistration 没有改动。
- **探针 v2**：`tools/lab_timeline_probe_v2.py`（sha256 `11585930…`）。相对 v1 只有四处改动，读取路径与 v1 完全相同：
  - location 规则；
  - `--batch K/N` 交错分批（空批次 fail-closed，pilot 只允许 1/1）；
  - 输出记录 `batch` 和 `limits`；
  - schema 名，以及收紧的 full 上限（1800 s / 16 GiB / 16 MiB）。
  - 用 v2 规则重算阶段 A 已保存的数据，4/4 通过。
- **校验器 v2**：`tools/validate_timeline_probe_v2.py`（`0770e49d…`）。
  - 单批模式核对批次、limits（600 s / 50 ms）、读盘预算和耗时；
  - `--coverage 4` 要求四批按顺序各自 VALID、登记相同，且合起来恰好覆盖 489 条。
- **测试**：`test_lab_timeline_probe_v2.py`（`c4f5d7fe…`）在 Windows 上 38 项通过（跳过 3 项）、WSL 系统 Python 3.10.12 上 38 项全部通过；v1 测试仍为 33 项通过。
- **合同**：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_FULL_CONTRACT.md`（= `_20261028_093554`，`27e0917e…`）。
  - 分批：四批分别为 123/122/122/122 条。
  - 估计：合计约 4,790 个分片、5.6 GiB、6.6 分钟（无争用）。
  - 每批强制上限：600 s / 630 s，4096 MiB。
  - 暂停：读盘超过 2.8 GiB 或耗时超过 360 s 时，即使 VALID 也先暂停。
  - 停止规则：上一批验收通过并报告之后，才开始下一批。
  - SSH 断开后至少等 635 s。
  - 打包批准时必须写明确认所覆盖的时间窗口。
  - test 命名空间的后备规则需要另外一次读取，不在本合同范围内。
- **复审**（same-family provisional）：
  - 026 PASS，有 12 条非阻断意见；
  - 027 PASS，有 7 条非阻断意见；
  - 028 PASS，剩余非阻断意见只影响被人为篡改的输出，已记录在验证记录中。
  - 被复审版本的只读副本：`../audit/reviewed-snapshots/timeline_probe_v2_20261028_094606/`。
- **执行政策**：`../config/execution_policy_20261028_094606.json`（`a94b6066…`）新增 `timeline_full_preflight`，四批的 `remote_execution_authorized` 均为 false，写有四条命令的哈希。
- **验证记录**：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_probe_v2_local_verification.json`。
- **当时状态**：没有执行任何服务器动作，四个运行目录为空。

阶段 B 第 1 批执行（2026-10-28 09:48–09:51）：
- **授权**：
  - 用户确认第 1 批运行期间另一主线不写这些 DB、现在可以跑低优先级读盘，并批准第 1 批命令，仅此一次。
  - 授权记录：`../config/execution_policy_20261028_094823.json`（`445b3905…`）。
  - 执行前按该版本核对，并确认运行目录为空。
- **执行**：命令原文执行一次，退出码 0，本地 84 s、探针 82.9 s；stderr 为空，stdout `9188c151…`。
- **验收**：带哈希门禁的校验返回 VALID。
- **结果**（工程证据，暂定计数）：
  - 123 条 / 1,190 个分片 / 5,923,931 帧；
  - 元数据 123/123 通过；
  - 段数全部等于分片数；
  - 有效 anchor 57,970/69,943（储备池 38,317，V0 19,653）。
- **预算**：读盘 1.16 GiB（估计 1.4），耗时 82.9 s（估计 100–180），没有触发暂停阈值。
- **影响**：1,190 个 DB 的 atime 更新；`write_bytes` 为 0；约 1.2 GiB 的页进入 page cache；一次 SSH 登录。
- **记录**：
  - `../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_full_b1of4_result.json`
  - `TIMELINE_FULL_B1OF4_IMPACT_REPORT_20261028_095101.md`
- **重新上锁**：`../config/execution_policy_20261028_095101.json`（`29f678cb…`）。
- **当时的下一项**：第 2–4 批需要用户批准，并确认两件事。

阶段 B 第 2 批执行（2026-10-28 09:52–09:55）：
- **授权**：用户确认两件事并批准第 2 批命令，仅此一次。记录在 `../config/execution_policy_20261028_095236.json`（`7d1b351f…`）。执行前已核对三点：命令哈希与 policy 记录一致；运行目录为空；距第 1 批结束已超过 60 s。
- **执行**：命令原文执行一次，退出码 0，本地 79 s、探针 78.0 s；stderr 为空，stdout `8d5e4dd6…`。
- **验收**：带哈希门禁的校验返回 VALID。
- **结果**（暂定计数）：
  - 规模：122 条 / 1,131 个分片 / 5,602,077 帧。
  - 元数据：122/122 通过。
  - 段数全部等于分片数。
  - 有效 anchor 54,824/65,772（储备池 35,139，V0 19,685）。
- **预算**：读盘 1.08 GiB，耗时 78.0 s，没有触发暂停阈值。
- **影响**：
  - 1,093 个 DB 的 atime 有更新；另有 38 个没有更新，数量正好等于本批 3 条阶段 A recording 的分片数，符合 relatime 规则（这些分片今天 08:40 刚读过）。
  - `write_bytes` 为 0；一次 SSH 登录。
- **记录**：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_full_b2of4_result.json`、`TIMELINE_FULL_B2OF4_IMPACT_REPORT.md`（均为 `_20261028_095431`）。
- **重新上锁**：`../config/execution_policy_20261028_095431.json`（`dc3a3c44…`）。
- **当时的下一项**：第 3–4 批需要用户批准，并确认两件事。

阶段 B 第 3 批执行（2026-10-28 09:57–10:00）：
- **授权**：用户确认两件事并批准第 3 批命令，仅此一次。授权记录：`../config/execution_policy_20261028_095748.json`（`239d77b3…`）。执行前核对了三点：命令哈希与 policy 记录一致，运行目录为空，距第 2 批结束已超过 60 s。
- **执行**：按命令原文执行一次，退出码 0，本地 85 s、探针 83.8 s；stderr 为空，stdout `d79eda10…`。
- **验收**：带哈希门禁的校验返回 VALID。
- **结果**（暂定计数）：
  - 122 条 recording / 1,206 个分片 / 5,891,436 帧；
  - 元数据 122/122 通过；
  - 每条的段数都等于分片数；
  - 有效 anchor 57,649/69,318（储备池 35,592，V0 22,057）。
- **预算**：读盘 1.15 GiB，耗时 83.8 s，没有触发暂停阈值。
- **影响**：
  - 1,200 个 DB 的 atime 有更新；另有 6 个没有更新，正好是阶段 A recording veh-28 的分片数，符合 relatime 规则。
  - `write_bytes` 为 0；一次 SSH 登录。
- **记录**：`../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/timeline_full_b3of4_result.json`、`TIMELINE_FULL_B3OF4_IMPACT_REPORT.md`（均为 `_20261028_095947`）。
- **重新上锁**：`../config/execution_policy_20261028_095947.json`（`067d78df…`）。
- **当时的下一项**：第 4 批需要用户批准。

阶段 B 第 4 批与覆盖检查（2026-10-28 10:00–10:03）：
- **授权**：用户确认两件事并批准第 4 批命令，仅此一次。授权记录：`../config/execution_policy_20261028_100056.json`（`c4168799…`）。执行前核对了命令哈希、运行目录为空，以及与上一批的间隔。
- **执行**：命令原文执行一次，退出码 0，本地 81 s、探针 79.4 s；stderr 为空。
- **结果**：122 条 / 1,149 个分片；元数据 122/122 通过；暂定有效 anchor 53,598；读盘 1.08 GiB；1,149 个 DB 的 atime 全部更新。单批校验 VALID。
- **覆盖检查**：带哈希门禁的 `--coverage 4` 返回 VALID：四批登记信息一致，恰好覆盖 489 条，没有重复。
- **阶段 B 汇总**：见 `../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/TIMELINE_FULL_STAGE_B_SUMMARY.md` 和 `timeline_full_stage_b_summary.json`（均为 `_20261028_100327`）。
  - 规模：489 条 / 130 个 vehicle-day，与登记容量一致。
  - 元数据：489/489 通过。
  - 时间线：每条的段数都等于分片数。
  - 暂定有效 anchor 合计 224,041 个。每条 recording 最少 29 个，中位数 323 个。按城市分，las_vegas 占 56%。V0 中 pittsburgh 只有 3 个 vehicle-day，boston 只有 4 个。
  - 成本：读盘 4.47 GiB（估计 5.6），探针合计 5.4 min（估计 6.6），`write_bytes` 0。
  - atime：4,632 个 DB 更新；其余 44 个正是阶段 A 的分片，08:40 刚读过，符合 relatime 规则。
- **重新上锁**：
  - 第 4 批之后：`../config/execution_policy_20261028_100254.json`（`3e4cefdc…`）。
  - 最终状态：`../config/execution_policy_20261028_100327.json`（`0ce3ce53…`），`EXECUTED_ALL_4_BATCHES_VALID_COVERAGE_VALID`，没有剩余的服务器授权。
- **下一项**（需要用户决定）：在本地按已登记的 B4 规则分配角色、生成记录级 manifest，并报告各角色的暂定窗口数。角色冻结需要用户另行批准；若 B 少于 80 个父日志，后备规则需要另一份合同。

B4 角色分配本地提案（2026-10-28 10:10–10:31，未冻结、未碰服务器）：
- **用户指示**：按已登记的 B4 规则在本地做角色分配，生成记录级 manifest，报告各角色的暂定窗口数和 B 的父日志数；只在本地做，不冻结、不碰服务器，做完先给用户看。
- **代码**：`implementation/b4_role_allocation/`（`role_allocation.py` `a7b72962…`，测试 12 项，Windows/WSL 均通过）。分配只用登记的身份字段；窗口数在分配之后才附上。
- **输入与门禁**：四批阶段 B 输出；运行前要求哈希与阶段 B 汇总一致、`validate_coverage` 通过、policy 显示阶段 B 已完成并上锁。
- **输出**：`runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run02/`（`allocation.json` `ac3d04d6…`）。`run01` 是复审时的版本，予以保留；两者的六个 CSV 逐字节相同。
- **结果**：
  - 天数分配：boston 11/4/6，las_vegas 16/6/9，pittsburgh 10/4/6，singapore 11/4/7。
  - 父日志：D0 195、V0 133、A 63、B 98（登记的预计值约为 178/71/107）。
  - 暂定窗口：D0 75,984、V0 78,141、A 27,519、B 42,397。
  - B 有 98 个父日志（≥ 80），不需要释放 `test`。
- **披露**：
  - 20 条由文件名推得的本地 nuPlan-mini 父日志被分配（D0 11、A 7、B 2：`2021.06.09.17.23.18_veh-38`、`2021.07.16.18.06.21_veh-38`）。这符合已登记规则，但历史账本要求冻结前先完成完整历史审计。
  - 50/20/30 指的是天数，不是父日志或窗口数。
- **复审 029**（same-family provisional）PASS：独立复算的全部分配和记录都一致。非阻断意见 3–7 已修复；修复后没有再复审，但输出 CSV 未变。
- **报告**：`runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_ALLOCATION_PROPOSAL.md`。
- **下一项**（需用户决定）：先做完整历史审计，再由用户批准角色冻结（范围为父日志和 vehicle-day 角色）。若需调整，走 `AMENDMENT_REQUEST.md`。

完整历史审计方案（2026-10-28 10:40–11:03，只写方案，未执行）：
- **用户指示**：先写完整历史审计的方案，只在本地只读审计，重点是 20 条 mini 父日志和旧资产（VAE 等）的训练数据来源；写好先给用户看，不执行任何服务器动作。
- **方案**：`runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/HISTORY_AUDIT_PLAN.md`（第 3 版 `_20261028_110245`，`185f398a…`）。
  - **范围**：606 个父日志，即 489 个已分配加 117 个排除项。
  - **方法**：只在本地扫描以下内容：WSL 项目树的全部路径段和可读内容；pickle、zip、npz 容器（不反序列化，丢弃数值）；工具导出的代码溯源；只看路径的 git 历史。
  - **H2**：读取本地 mini 的 `lidar_pc.token` 和 `log.logfile`，做 token → 父日志的映射，需要用户单独确认。
  - **事先定好的规则**：暴露等级 E0–E3、EX、U，以及预先写定的处理建议。储备池中出现 E3 时，建议按整天隔离，与 117 个排除项的处理一致，经 `AMENDMENT_REQUEST.md` 提出。
  - **阳性对照**：重现 pilot 的 32 token → 17 父日志映射；只从历史目录就能把这 17 个判为 E3；另加分通道标准。
- **复审**：
  - 030 判 BLOCK：原方案漏查路径中的 scene token；对照检验是循环的。
  - 修订后 031 判 PASS，提出 10 条非阻断意见，已写入第 3 版第 11 节；第 11 节将在 H0 工具复审时一并检查。
- **事实核对**：1,703 个路径中含 265 个 token；pilot 的 32 个 token 全部出现在 `diagnostic_r1_val_v1` 的路径中，所以阳性对照 2 可行。
- **当前状态**：没有执行任何审计，没有读 WSL 文件或 mini 数据，没有服务器动作。下一步由用户决定是否批准方案；批准后先做 H0（工具与合成测试，再经 fresh review），H1 和 H2 分别审批。

历史审计 H0（2026-10-28 11:06–11:33，本地工程，未读真实数据）：
- **批准**：用户批准方案第 3 版并要求先做 H0。授权已记入 `config/execution_policy_20261028_110626.json`（`8acce298…`）：只授权 H0，H1 和 H2 都未授权。
- **工具**：`tools/history_audit_v1.py`，含 scan、mini-map、grade 三种模式，配套合成测试 `test_history_audit_v1.py`。Windows 18 项通过（跳过 1 项 symlink 测试），WSL 18 项全部通过。
- **复审 032 判 BLOCK，5 条阻断意见**：
  1. 小数的数字部分会被当作 token 写进输出；
  2. 遇到大文件或格式异常的文件会中止整次运行；
  3. 内容分类器漏判多种 E3，而且漏判都偏向宽松；
  4. pickle、npy、压缩包的提取会漏掉证据；
  5. 判定常量没有事先固定，面板对照永远不会失败。
- **处理**：第 3 条要改判定规则，需要用户决定。已起草 `runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/HISTORY_AUDIT_PLAN_20261028_113143_v4_draft.md`（`1d3d9202…`），新增第 12 节，涵盖：
  - 更严的 E3-内容认定；
  - 汇总指标归为 E2；
  - 无法解析的结果文件从严判为 E3；
  - 纯数字字符串不视为 token；
  - 常量配置与 H1 批准的哈希绑定，面板对照改为可以失败；
  - 序号通道规则；
  - 工程修正。
- **当前状态**：等用户决定第 12 节；工具暂不修改；`HISTORY_AUDIT_PLAN.md` 仍是已批准的第 3 版。

历史审计 H0 第二轮（2026-10-28 11:37–12:15，本地工程，未读真实数据）：
- **批准**：用户批准方案第 4 版第 12 节，冻结版本为 `HISTORY_AUDIT_PLAN_20261028_113759_v4.md`（`c8a4a58d…`）；policy 记录在 `config/execution_policy_20261028_113759.json`。
- **配置**：冻结配置 `history_audit/audit_config_v1.json`（`e4233146…`）。
- **工具**：按第 12 节重写 `tools/history_audit_v1.py`（`c9dda5fe…`）。测试结果：Windows 29 项通过（跳过 1 项）；WSL 29 项通过（跳过 2 项，均为需要 numpy 的用例）。
- **复审 033（BLOCK）**，主要问题：
  - protocol 5 的 numpy pickle 读错；
  - pickle 中的结构化数组、protocol 0–2 的 `|S` 数组仍会漏判；
  - 汇总指标被过度归为 E2，ID 外有一层包装时被判为 E1，小数识别不全；
  - 候选集合规则偏离方案第 5 节，这是我的实现错误。
- **处理**：起草第 5 版第 13 节（`history_audit/HISTORY_AUDIT_PLAN_20261028_121347_v5_draft.md`）：
  - 13.1：记录范围规则，需要用户决定；
  - 13.2：对已批准规则的澄清，包括把候选集合改回第 5 节；
  - 13.3：工程修正；
  - 13.4：局限。
- **当前状态**：工具暂不修改，等用户决定 13.1；H1、H2 未授权。
