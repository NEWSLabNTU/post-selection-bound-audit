# 登记稿 v0.68：候选历史信息审计结论、步长勘误批准、STAT 依赖门解释（待用户批准）

状态：草案。用户批准后，由执行方把本文件按原样存入 `research_execution_2026-10-23\policy_design\`，计算 SHA256 并写入 READINESS_STATUS 与研究日志；批准前不具有登记效力。
依据：CL v0.67 盘点报告 `cl67_training_gate_inventory\INVENTORY.md`（SHA 72e66c0c…）及其引用的源码行；协议 V1.2（SHA 9e69eb48…）。

## A. 候选历史信息审计结论（对应协议第 160 行、§8.4 第 2 项）

A1. **转换器层不按未来信息保留或丢弃 track**（已核）。ScenarioNet nuPlan 转换器（commit d4acdb5f，`utils.py` SHA 70a31a49…）在 `extract_traffic` 中按对象类型收集全部 track；Task C `anchor_81_adapter.py`（96e58bc6…）无目标或 agent 过滤（第 60 行 docstring）；`anchor_backward_velocity_adapter.py`（d1f1f2fb…）只改写 ego 速度，不增删 track；写出入口登记 `target_filtering = NONE_IN_CONVERSION_ENTRY_DOWNSTREAM_UNITRAJ_ONLY`。

A2. **原生 agent 选择只用历史帧**（已核）。绑定 `base_dataset.py`（c190bd89…）第 544–549 行以 `obj_trajs_past` 做坐标变换；第 600–606 行以历史窗内至少一帧有效为候选条件（`valid_past_mask`）；第 620–624 行按历史末帧（锚点帧）到中心的距离排序取前 `max_num_agents`，当前帧无效者距离置 1e10 排在最后而非删除；未来数组只被同步截取（第 629–634 行），不参与排序。

A3. **S0 候选池定义**（登记）：每条记录的候选池 = 该场景中历史窗（21 帧含锚点）内至少一帧有效的非目标对象；S0 = 其中按 A2 规则进入前 K 槽位者（AutoBot K=14，槽位 0 为目标）。当前帧无效的候选沿用原生距离处理并单独计数。逐窗 N 以此定义统计（§C）。

A4. **目标资格过滤器使用了未来帧信息**（已核，如实登记）。`trajectory_filter`（第 993–1033 行）的 `valid_length/track_length ≥ 0.5` 与 `moving_distance ≥ 2.0 m`（VEHICLE）由 MetaDrive 在整段 81 帧（21 历史 + 60 未来）上计算；`future_mask` 被读取但在绑定版本中不参与排除。这是**目标资格**规则，与协议 §2.2 第 3 条“训练目标为通过冻结 `trajectory_filter` 的全部 VEHICLE”一致，Task A 的 705,826 个登记目标即按此规则产生；它不改变 A1–A3 的候选池结论。登记为已知性质，不作修正。

A5. **由 A4 引出的 dev 分叉（待 dev 回执后裁定）**：协议 §2.3 的 ego 评分资格（+0.1–3.0 s 有效帧）与原生过滤器的目标资格不是同一规则；dev 中可能存在通过评分资格却未通过原生过滤器的 ego（如全窗位移不足 2 m）。dev H5 回执将给出 FILTER_CONFIRMED 的 ego 缺失清单；届时二选一登记：(i) dev 登记评估总体 = 通过原生过滤器的 ego，缺失者作为“无合格窗口”单位报告；(ii) 为 dev 的 ego 另行登记一条绕过位移条件的写出规则（属预处理变更，须重查样本门控）。本稿不预设选项。

## B. 共同训练步长勘误的批准（对应 §8.4 第 1 项之步长部分）

B1. 用户批准 `PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md`（SHA 542c2110…）为 V1.2 的不可变勘误：八个候选步长各自独立派生名单与预算（Task A `REPORT.md` 第 40 行规则），s*=2 s（`task_E\v0_7\DECISION_RECORD.md`，SHA 7237dede…）。批准后文件改名去掉 DRAFT 并绑定 SHA。
B2. Task A 的“训练锚点至少一个合格目标”条件（`ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md`，SHA 59779de2…）同样按勘误登记。
B3. 4 TB 余量在预算表中采用 10-23 的历史 df 快照，启动时以新鲜 df 与实时账本复核（已在 H5 合同四闸中执行），登记为执行规则而非预算表修订。

## C. 逐窗 N/L/A 登记的执行方式（对应 §8.4 第 1 项之计数部分）

C1. 定义沿用 `SEVENA_INPUT_CONTRACT.md`（SHA f0c3ff26…）：N = A3 的候选池大小；L = max(N−K, 0)；A = K×L；K: AutoBot 14、Wayformer 31。
C2. 产出方式：一次只读遍历训练 69,149 与 dev 2,915 个场景文件（按各批允许名单的 SHA 核对后读取），对每个登记目标计算 N 并写入 `window_manifest`（模板 f4f7f0f5…），用 `seven_a_tools.py`（b895a371…）汇总 L、A、合法窗/recording/day 计数与分位数。不改任何场景文件。安排在 H5 完成之后执行，约 3 小时（估计）。
C3. B 线 40 天 full 的合格日数、截断日数、候选动作标签量由同一产出派生（补登记 §6.2 第 2 条）。

## D. STAT-INFERENCE 门的分段解释（对应 §8.4 第 4 项，协议第 281、283 行与补登记 §6.2–6.3）

D1. **训练前须完成**：统计实现与单元检查（已完成，VERIFICATION_REPORT 9/9）；合成验证的全部情景（5 情景 × 4 效应，外层 2,000、内层 10,000；已完成 iid_normal/效应 0，其余 18 组合待跑）；元数据跨日依赖审计（已完成）。
D2. **训练后、确认前须完成**：开发侧跨日依赖诊断（协议第 217 行、DEPENDENCY_AUDIT_REPORT 第 31 行），因其输入是 dev 上的模型结果，在训练前无法产生。用户据此登记：§8.4 第 4 项中“开发侧跨日依赖审查”的完成时点为 7b 放行前，而非训练前；其余条目仍为训练前。
D3. 失败规则不变：iid 基准情景 family 错误覆盖率超过 0.0646201915 则不放行统计代码；跨日依赖情景只是失效压力测试。

## E. 用户批准项（逐条勾选）
- [ ] A1–A4 作为审计结论登记；A5 作为待裁定分叉登记
- [ ] B1–B3 步长勘误与“至少一个合格目标”勘误批准
- [ ] C1–C3 逐窗登记的执行方式
- [ ] D1–D3 STAT 门的分段解释
