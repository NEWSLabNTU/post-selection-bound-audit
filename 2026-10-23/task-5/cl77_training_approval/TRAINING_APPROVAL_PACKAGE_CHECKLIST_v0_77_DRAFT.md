# 训练审批包清单 v0.77（草案，2026-10-28 16:30）

状态：清单与排序，不是执行提示、不是审批。接续 `cl64_training_prep\TRAINING_AND_S0_CHECKLIST_v0_64.md`，并入 10/27 盘点（`cl67_training_gate_inventory\INVENTORY.md`）、v0.68 两份草案、修订 v0.74 与今日第 8 批验收 / 阶段 C 的结果。标注：**已核** = 从文件读到；**待产出** = 文件不存在；**待批准** = 草案已有、等用户签；**待裁定** = 需要先看数据再定。

## 0. 结论先行：训练开始前的真实关键路径不是 H5

协议 v1.2 第 290 行第 4 条："完成 7a 数据计数与共同步长登记、候选历史信息审计、训练配置和 STAT-INFERENCE。任一未通过不得训练。"（已核）。H5 预计 10/29 上午跑完；下面四项里**没有一项**已经完成。它们大部分不依赖 H5，可以从现在起并行做。若今天把 §A 的用户决定签掉、执行方并行产出登记文件、云端跑合成验证，训练最早可在 10/29 下午（H5 完成 + 补证 + dev 裁定之后）启动；任何一项拖到 H5 之后再开始，训练就跟着后移。

## A. 协议 §8.4 的四道门（训练前，缺一不可）

| 门 | 现状 | 产出物 / 任务 | 何时能做 | 谁签 |
|---|---|---|---|---|
| A1 7a 计数与共同步长登记 | 步长：八候选独立名单、预算表、s*=2 s 决定记录**已核**；步长勘误 `PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md`（542c2110…）与"至少一个合格目标"勘误（59779de2…）**待批准**（v0.68 登记稿 B1–B3）。逐窗 N / L / A 与分位数：**待产出**（只有工具 `seven_a_tools.py` 与输入契约）。 | (1) 用户批准 v0.68 B1–B3 → 勘误去 DRAFT 并绑定 SHA。(2) 新任务 **CL v0.78 逐窗计数扫描**：只读遍历 69,149 训练 + 2,915 dev 场景，按 v0.68 C1–C3 定义算每条登记目标的 N（候选池 = 历史窗内至少一帧有效的非目标对象；审查方推断 N 在同一场景内对各目标相同、等于历史有效对象数 − 1，待执行方按 base_dataset.py 第 600–624 行核对后登记），写 `window_manifest` 并用 `seven_a_tools.py` 汇总 L、A、合法窗 / recording / day 与分位数。 | (1) 今天。(2) 实现与本地测试今天；服务器扫描在阶段 C 结束后，估计 3.2 h（按 EXPECT 实测 0.16 s/场景）；可与 CL v0.76 同一只读窗口，顺序进行。 | 用户 |
| A2 候选历史信息审计 | 源码逐行核对**已核**（INVENTORY §2.2）；登记文件**待批准**（v0.68 登记稿 A1–A4）。A5 dev 分叉**待裁定**：需要 dev 批的 FILTER_CONFIRMED 缺失清单（阶段 C 的 dev 批产出）。 | 用户批准 A1–A4 → 存入 `policy_design\` 并绑定 SHA；dev 批 COMMITTED 后出缺失清单，按 A5 二选一登记（(i) 评估总体 = 通过原生过滤器的 ego，缺失者作"无合格窗口"单位报告；(ii) 另立 dev ego 写出规则——属预处理变更，须重查样本门控）。审查方立场：倾向 (i)，理由是 (ii) 改变数据定义且要重跑 dev；待看清单数量再定。 | A1–A4 今天；A5 在 dev 批之后（10/29 上午）。 | 用户 |
| A3 训练配置冻结 | `TRAINING_CONFIG_FREEZE_SPEC_v0_68_DRAFT.md` **待批准**，其 §7 五项用户决定未签；六个登记文件（RESOLVED_MODEL_CONFIG.json、REPO_LOCK.json、ENTRYPOINT_DEVIATION_REGISTER.md、REFERENCE_DEFINITIONS.md、CHECKPOINT_AND_OUTPUT_RULES.md、ego_scorer.py + 单测）与 CONFIG_LOCK_AUDIT.md **待产出**（10/27 全盘检索不存在）。batch size 需 ≤100 步 GPU 试跑另批。 | 用户签 v0.68 §7 五项 → 执行方按规格从绑定源码抄录生成六个文件（**不得凭记忆填数**）→ 用户批准 CONFIG_LOCK_AUDIT。 | 决定今天；文件生成本地、与阶段 C 并行；GPU 试跑待 H5 完成后、单独授权、`nvidia-smi` 确认无他人占用。 | 用户 |
| A4 STAT-INFERENCE | 统计实现、单元检查、iid_normal × 效应 0 正式合成、元数据依赖审计**已核**；其余 18 个情景×效应组合**待产出**（`PR\synthetic_formal_v2\` 不存在，`PROMPT_CL_v0_69_stat_synthetic_cloud.md` 未执行）；"开发侧跨日依赖诊断在 7b 放行前而非训练前"的分段解释**待批准**（v0.68 D1–D3）。 | (1) 在云端电脑执行 CL v0.69（纯合成、不碰真实数据、不连服务器）。(2) 用户批准 D1–D3。复核线 0.0646201915 只对 iid 基准情景的效应 0 有放行含义。 | (1) 现在就能启动；耗时未知——先跑一个组合计时再排期。(2) 今天。 | 用户 |

## B. 训练集冻结记录（H5 侧；阶段 C 结束后一次性成文）

| 项 | 内容 | 来源 | 现状 |
|---|---|---|---|
| B1 二十个训练批绑定 | 每批：batch_id、token、账本终态（COMMITTED / 第 8 批 CLOSED_RESIDUAL + ACCEPTANCE e85e1ae1…）、0.h5 SHA、provenance SHA、tree_state、\|S\|、\|A\|、\|H\|、类 I 计数与明细、int 形式 kalman_difficulty 条数、WRITE/EXPECT/VERIFY 墙钟 | 阶段 C `progress.jsonl` 与各批回执；第 6 批 r2 / 第 7 批回执；第 8 批 ACCEPTANCE | 第 6 r2、7、8、9 批已有；其余随阶段 C 产出 |
| B2 第 6、7 批补证 | CL v0.76 两条 SUPPLEMENT 记录：CONSISTENT / DIFFERENCES_REGISTERED（含缺失目标逐条）/ BLOCKED | CL v0.76 阶段 B | 待产出（阶段 C 结束后 ~30 min） |
| B3 目标总数登记 | 实际记录总数 Σ\|H\| 对期望 705,826；差异 = 各批类 I 之和（第 8 批 +1、第 9 批 0、…）± 第 6/7 批缺失数；按 §8.2 写"期望 705,826 / 实际按批登记" | B1 + B2 | 随 B1 |
| B4 dev 绑定 | dev 0.h5 / provenance SHA、ego 记录数、FILTER_CONFIRMED 缺失清单（锚点、原因）、A5 裁定结果 | 阶段 C dev 批回执 | 待产出（10/29 上午） |
| B5 读取与预处理绑定 | `base_dataset.py` c190bd89…（worker patch 后）、AutoBot 预处理配置 c9986209…（max_num_agents 15 / roads 256 / points 20、remove_outliers=False）、checker dee55254…、MetaDrive f4b440f4…、读取时不重排 | 已有绑定文件 | 已核 |
| B6 定义与边界声明 | 目标定义 = E_stored（修订 §2.1）；总体边界 = "已冻结的 A 采样锚点清单内、按 E_stored 定义的目标集合"（§2.6）；A 勘误（§8.1）与 devkit 五处读取结果（B-2，14/14，1.461 m 成立）；第 6/7 批若有缺失目标，逐条列入边界 | 修订 v0.74 APPROVED b1022060… + ADDENDUM c9c6e58e… + B-2 报告 | 文本待成文 |
| B7 余量表（10/24 定为审批包固定项） | 每批：actual（已提交）/ 预占 R / 上限 / 写前峰值；阶段上限与 4 TB 底线的最终读数；提交后 df | 账本 RPC status + 回执 + 阶段 C 收尾 | 随阶段 C 收尾 |
| B8 遗留产物处置（不阻塞训练） | 第 6 批 run-1 保留产物（HELD_CLOSED，28.5 GB）；旧 1 GiB HELD 973eb53b… | 现状登记 | 待用户决定；空间充裕（free ≈ 8.0 TB），可留到训练后 |

冻结记录成文为 `TRAINING_SET_FREEZE_v1.md` + `.json`（绑定上述全部 SHA），用户批准后不再改；之后任何对 H5 的改动都是新版本。

## C. 训练运行登记（随 A3 冻结文件一起定）

- C1 种子：协议锁定 20261006 / 20261007 / 20261008；三种子全跑还是单种子先行（v0.68 §2.4）——**待用户决定**；单种子先行须登记"三种子待补"，结论相应限定。
- C2 GPU：只在单独授权且 `nvidia-smi` 确认无他人占用时进行（协议 §8.5）；今日 13:18 / 13:37 / 14:10 三次读数 GPU 空闲（155 MiB / 32,607 MiB，只有 Xorg 与 gnome-shell），10/27 曾有他人占 13.7 GB，启动时必须重读。
- C3 保留项：checkpoint（model/optimizer/scheduler/RNG/epoch/global_step）、split/anchor/target manifests、配置、代码 commit、环境 lock、构建日志与哈希（协议第 111 行）。
- C4 空间：checkpoint 与日志进入空间账本（协议第 121 行）——输出目录 `P/runtime/train_autobot_v1/<seed>/` 是否以预占形式进账本、R 取多少，**待定**（估算依据：checkpoint 大小 × epoch 数）。
- C5 执行外壳：沿用内核约束外壳，Landlock 写域加输出目录与 `/dev/nvidia*`，cgroup 内存上限另定；外壳验证加一条"容器内可见 GPU 且只能写输出目录"（新 V 测试，B-3 的 Landlock 演练方法可直接复用）。
- C6 入口与零访问：ENTRYPOINT_DEVIATION_REGISTER.md（相对上游 train.py 的每处偏离 + 非目标模型占位模块零访问证据）。

## D. 训练后、进入 headroom 研究前的最低可用性门（协议 §3.3；不阻塞训练启动，但其定义须在训练前冻结）

- D1 训练、checkpoint、恢复续训、确定性评估链路通过。
- D2 同一输入重复前向：轨迹最大差 ≤ 1e-5 m，模态分数最大差 ≤ 1e-6，Top-1 槽位相同。
- D3 dev matched 上 Top-1 ADE 优于常速度参照；minADE@6 优于冻结的简单多模态参照；配对 vehicle-day bootstrap 95% 区间上界 < 0。参照定义按 v0.68 §3.1–3.2 冻结（CV：末两有效帧速度外推 30 帧；K=6：CV + ω ∈ {±0.1, ±0.3} rad/s + a = −2 m/s²，概率均匀）；评分器 `ego_scorer.py` 按 §4（+0.1–3.0 s、`ego_evaluation_eligibility` 掩码为评分权威、vehicle-day 等权）。
- D4 未通过：报告为训练失败或弱模型，不得用其否定假说。

## E. 建议的签批顺序（最短路径）

1. **今天**：用户签 v0.68 登记稿 A1–A4、B1–B3、C1–C3、D1–D3（A5 留空待裁定）；签 v0.68 冻结规格 §7 五项（含 C1 种子策略）。→ 执行方：勘误去 DRAFT 绑定 SHA；生成 A3 六个登记文件；云端启动 CL v0.69；本地实现 CL v0.76 阶段 A 与 CL v0.78（逐窗计数）。
2. **10/29 上午**（阶段 C 退出后）：一次只读窗口依次跑 CL v0.76 阶段 B（~30 min）与 CL v0.78 扫描（~3 h）；dev 缺失清单 → A5 裁定；SERIAL_RUN_REPORT_v4 审查。
3. **10/29 中午**：成文 TRAINING_SET_FREEZE_v1（B1–B7）；CONFIG_LOCK_AUDIT 批准；v0.69 结果登记（若已完成）。
4. **10/29 下午**：GPU 批大小试跑（≤100 步，单独授权）→ 训练审批包汇总 → 「批准训练（种子 1 / 三种子）」。

## F. 本清单之外、与训练无直接依赖的待办（不排进关键路径）
- 阶段 2 协议 v0.71（`cl70_stage2_protocol` 草案 v0.70）与 S0 恒等重放读取端（v0.64 §二）——训练期间推进。
- 第 6 批 run-1 保留产物与旧 1 GiB HELD 的处置。
- 论文数据节的 §2.6 边界与 §8 勘误文本——随 B6 一起写。
