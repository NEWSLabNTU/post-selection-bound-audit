# 正式网格执行链：缺口与设计（v5）

**状态：** 设计文件。只是实现计划，不授权任何服务器动作，也不修改合同或预注册。实现完成后在服务器上测试，再由用户转交 Codex 复审。每个批次、每个服务器动作都要单独批准。

- **v5 的修订：** 依据 Codex 第 4 轮复审第 1–3 项：
  - U 的三条批准路径；
  - Q 第一段的判定规则；
  - E-det 改用同一个墙钟窗口计算吞吐；
  - C7 第二段改为针对已释放目标的独立只读动作，并给出按失败阶段区分的合法缺档表。
  决定记录改为 `DELEGATED_DECISIONS_V4.md`。v4（`23779ef7…`）保留作为历史。
- **v4 的修订：** 依据 Codex 第 3 轮复审第 2–4 项：
  - E 入口核对 U 的批准来源；
  - 两段验收；
  - 数值失败的完整分类；
  - E-det 的吞吐放行标准；
  - C10 的分类。
  决定记录改为 `DELEGATED_DECISIONS_V4.md`。v3（`d88844e3…`）保留作为历史。
- **v3 的修订：** 对应 Codex 第 2 轮复审第 4、5 项；决定记录改为 `DELEGATED_DECISIONS_V4.md`。
- **历史版本：** v2（`ae2c6d3c…`）、v1（`e7d43629…`）都保留不改。

## 一、作业与顺序（D6）

| 阶段 | 作业 | 条数 | 入口 | 依赖 |
|---|---|---|---|---|
| E | 工程覆盖（D3） | L：23；Q：第一段 6，第二段 15（Q-a）或 21（Q-b） | **工程入口**（purpose `engineering_coverage_E`），不走 formal gate | readback 已验收；`compute_u_v2` 的输出、用户对 U 与规模的确认（必要时加用户裁定）；E 的计划已登记并批准 |
| E-det | 并行确定性探针：3 条短跑，每条 960 步 | 3 | 工程入口（`determinism_probe`） | 与 E 同一份冻结代码 |
| E-nf | 在 V0 上统计 E 各 run 最佳 checkpoint 的非有限预测比例 | 1 个动作 | 只读评估入口（C10） | E 的 readback |
| W | 预注册写入：第 2 步修订、S6 冻结、必需作业与判定口径 | — | 本地写入流程 | E 之后网格已锁定；用户确认 |
| C2 | codec-2 训练 | 1 | 正式 codec 入口 v3 | W |
| G-full / G-ego_only / G-ego_map | 每批 21 条（18 条主两臂 + 3 条 joint） | 63 | formal entry | 按顺序进行，上一批验收后再开下一批 |
| G-c2 | codec-2 output_only | 9 | formal entry | C2 完成，且各 q 的选择已锁定 |

- **串行：** executor v13 拒绝同时存在其他占用，所以各个动作串行执行。
- **时间窗不保证跑完：** 每批 72 h 的时间窗不保证跑完。截止时尚未启动的 run 记为 NOT_STARTED_DEADLINE，以原身份排进下一份计划，下一份计划需要用户批准。

## 二、批次 E（对应第 2 轮第 4 项）

1. **工程入口 `formal_eng_coverage_run_v1`，结构上仿照诊断入口：**
   - 读取 E 的计划，计划由用户批准，SHA 固定；
   - **U 的批准来源**（第 3 轮第 2 项，第 4 轮第 1 项）。工具 `u_approval_check_v1` 按 `compute_u_v2` 的状态，走三条路径之一：
     - **正常路径**（`COMPUTED_PENDING_STAGE2_BUDGET`）：用户的确认记录写明预算上限 U_max 和 U；核对 U = min{t ∈ qualifying_t_k : t ≤ U_max}。预算内没有合格值时拒绝开跑。
     - **待裁定**（`PENDING_RULING_ON_UNDEFINED_RATIO`）：用户的裁定记录对每个未定的 t_k 写明按合格处理还是按不合格处理；按裁定重算合格集合，再走正常路径核对。缺少任何一项裁定都拒绝。
     - **无法确定**（`U_UNDETERMINED`）：拒绝开跑，并报告用户。这种情况只能通过预注册修订解决。
     - 三条路径都还要核对：计划中的 U 与上述结果一致，并核对各份记录的 SHA。
   - 核对每条 run 的 (q, head, lr, seed, attention, U) 与计划一致；
   - 不要求 S6 冻结，也不读 B；
   - 产物一律标为工程用途，不进入正式选择、U 或 B 评分。
2. **条件路径预先批准：**
   - Q 路线的计划里同时写好 Q-a 与 Q-b 两份第二段清单，以及选择它们的机械规则（D3 第 6 条）；
   - 第一段 readback 之后，由工具 `lock_q_grid_v1` 读验收结果，输出 Q-a 或 Q-b 以及证据 SHA；
   - 第二段作为单独的动作批准与执行。
3. **E 专用口径**（实现为 `eng_gates_v1`；第 3.4 节保持不变）：
   - **完成：** 跑满 U 步；V0 每 U/20 步评估一次。
   - **数值门**（所有 E run）：loss、梯度元素、FP64 范数、更新后的参数与 AdamW 状态、V0 预测全部有限；零清零；零 FP32 溢出回退。
   - **学习门**（所有 E run，包括参照 run）：末尾 5 点的中位数优于第 0 步；从第 U/5 步起，连续两点超过此前最佳的 3 倍就算不通过。
   - **低端检查**（只用于低端 run）：不超过参照 run 的 1.5 倍；参照 run 本身也必须通过数值门和学习门。
   - **结果分类**按 D3 第 5 条：经验收的失败、NOT_STARTED（重新排入）、UNKNOWN（先确认终态和占用）、有证据的基础设施失败（重试一次）、传输失败（重新 readback）。
   - **只对两段验收都完成（C7）的 run 判定是否通过。**
   - **Q 第一段：**
     - 有任何一条经验收的稳定性失败（NUMERIC 类的 `FAILED_ACCEPTED`，或 `COMPLETE_ACCEPTED` 但没通过门槛），就走 Q-b；
     - 只有 6 条全部 `COMPLETE_ACCEPTED` 并且都通过门槛，才走 Q-a；
     - 其余情形，按登记规则能收尾的先收尾（重新排入、确认终态、对有证据的 OOM 或断连重试一次、重新 readback），收尾后再判；收不了尾的（例如没有 OOM 或断连证据的 OTHER 失败），停下报告。
   - **E 的其他 run 出现 OTHER 失败**（没有 OOM 或断连证据）：停下报告。
4. **E-det（并行确定性与吞吐探针）：**
   - **配置：** 同一配置 3 条，每条 960 步，开记录器；两条同时准入（并行上限 2），一条单独准入。
   - **逐位比较：** steps.jsonl 中的 loss 与实际 lr 序列，以及最终 checkpoint 的 SHA。
   - **计时：** trainer v7 在结果中写入 `training_started_at_utc` 和 `training_finished_at_utc`（墙钟时间，从第 0 步评估之后开始，到 finalization 之前结束）。E-det 的验收要求这两个字段存在。
   - **吞吐：**
     - 单独那条：960 / (finished − started)；
     - 并行的一对：1,920 / (较晚的 finished − 较早的 started)，即用同一个墙钟窗口，不把两条各自的速率相加。
     - 例：单跑 100 s；并行两条分别用了 100 s 和 240 s 且同时开始，则这一对为 1,920 / 240 = 8 步/秒，低于单跑的 9.6 步/秒，不放行。
   - **重叠：** 两条训练区间的交集，必须至少占每一条自身训练时长的 90%。达不到，或时间戳缺失，就无法证实是并行，正式批次维持 1 条。
   - **放行两条并行**，三项同时满足：
     - (a) 三条逐位一致；
     - (b) 这一对的吞吐不低于单独那条的 1.2 倍；
     - (c) 重叠达标。
     任何一项不满足，正式批次只用 1 条。
   - **产物：** `DETERMINISM_REPORT.json`，记录三条的吞吐、比值、逐位比较结果，以及测量时的 GPU 占用快照。
   - **预算：** 约 1 小时 GPU。只有两段验收都通过的 E-det run 才计入比较。
5. **E-nf（C10，只读评估入口）：**
   - **按 checkpoint 类型分开统计：**
     - 两段验收都通过的 COMPLETE run：取最佳 checkpoint，作为产品评估；
     - 失败但前缀有效的 run：取前缀 checkpoint，标为 `CALIBRATION_PREFIX_ONLY`，只作诊断；
     - 没有 checkpoint 的 run：列为"无法评估"，写明原因（第一次评估之前就失败，或未开始）。
   - **统计：** 加载 checkpoint，在 V0 上推理，统计含非有限坐标的记录数和比例。不写训练产物。
   - **产物：** `NONFINITE_V0_REPORT.json`，包含每类的条数与比例，以及无法评估的清单。
   - **预算：** 约 1 小时 GPU。比例大于 0 时报告用户。

## 三、正式链的改动（v2 的 C1–C9 保留；以下是 v3 的补充与更正）

**C1 正式入口与 boundary v16：** 与 v2 相同，包括：
- 冻结网格白名单；
- codec-2；
- attention 一致性；
- 逐项核验 10 个 value；
- codec-1 按复用的五个条件认可。

**C2 trainer v7 与 run v16（对应第 2 轮第 5 项）：**
- trainer v7：
  - lr 来自 gate，必须属于冻结网格或 E 计划；
  - **attention 显式传入**；
  - 诊断 variant 只用于诊断。
- run v16：
  - **允许在没有诊断 variant 的情况下开记录器**。run v15 第 284–296 行要求"开记录器就必须有诊断 variant"，正式和 E 的请求改为：记录器参数块存在，并且 attention 显式传入；
  - 诊断批次的旧组合（variant 与 attention 配对）仍然只在诊断入口里接受。

**C3 产物契约 artifacts v7（joint，以及正式和 E 的记录器）：**
- **成功：**
  - completion、provenance 摘要、V0 曲线；
  - 发生过重缩放时，必须有重缩放日志，且条数与 provenance 一致；没有重缩放时不能有日志；
  - 记录器的 steps 行数等于 actual_updates，每行带 32 个 batch 索引；第 0 步行与结果一致；
  - **不能有 TRUNCATED.json**。
- **失败：**
  - trainer v7 的失败记录：键集与 v6 相同，另加 `failure_class`、`failure_kind`、`failure_evidence` 三个字段；`diagnostic_variant` 为 null，`attention` 等于请求值。
  - **`failure_class=NUMERIC`**，`failure_kind` 取以下之一：
    - `nonfinite_loss`；
    - `nonfinite_gradient_element`（带参数名和计数）；
    - `nonfinite_total_norm_fp64`；
    - `nonfinite_parameter_or_optimizer_state`（更新后检查参数和 AdamW 的 m、v，带张量名）；
    - `nonfinite_v0_prediction`（评估时出现非有限预测或 ADE，带 update 和记录数）。
  - `failure_evidence` 至少包含 update、阶段，以及触发检查的名称和张量清单。
  - **`failure_class=OTHER`：** 其他异常，包括 I/O、配置、OOM 和超时，`failure_kind` 写明具体是哪一种。
  - **阶段：**
    - trainer 写入的阶段：setup、flops_measurement、step0_evaluation、training、finalization；
    - run 自身写入的阶段：`worker_finalization`、`parent_acceptance`，键集沿用 v5，`failure_class` 一律为 OTHER。
    - 这些阶段都保留。
- joint 的 codec 检查：codec-1 冻结，梯度为 None。

**C4 stage v18：按经核验的失败类型暂停（对应第 2 轮第 5 项）：**
- 子进程退出码 2 不再直接当作数值失败（stage v17 第 541–543 行对配置、I/O 错误也返回 2）。
- 每条 run 结束后，stage 在服务器上用 artifacts v7 校验它的失败记录：
  - 校验通过且 `failure_class=NUMERIC`：判为 `NUMERIC_FAILURE`；
  - 退出码非 0、但没有有效的数值失败记录：判为 `OTHER_FAILURE`；
  - 退出码 3：仍是显存不足、未开始训练，按原规则重新准入。
- 判为 `NUMERIC_FAILURE` 或 `OTHER_FAILURE` 之后，都停止准入新的 run（保守做法），已在运行的 run 跑完。批次以 `PAUSED_AFTER_FAILURE` 结束，结果里写明失败类型、触发的 run 和未启动的 run 清单。

**C4b 暂停终态的端到端路径：**
- supervisor v15：把 `PAUSED_AFTER_FAILURE` 当作终态，写进信封；
- accept v15：把 `PAUSED_AFTER_FAILURE` 列入 RELEASE_OUTCOMES，readback 对每条 run 照常分类；
- reconcile：释放占用；
- 未启动的 run：报告用户后，以原身份写入新的批次计划，单独批准。
- 测试：在合成的失败下，从暂停一直走到释放占用。

**C5 common v24：** 与 v2 相同，计划与策略投影参数化，包括阶段、entry、run 集合、U、请求字段、配额。

**C6 codec v3：** 与 v2 相同，codec_id 与 seed 来自请求，并做 codec-2 的产物验收与质量报告。

**C7 两段验收（对应第 2 轮第 5 项、第 3 轮第 4 项；适用于 E、E-det 和正式批次）：**
- **第一段**（终态 readback）：
  - 核对终态、占用释放，以及产品文件：completion、provenance 摘要、V0 曲线；有重缩放时加重缩放日志，失败时加失败记录；
  - 记录器文件（steps、diagnostics、TRUNCATED 标记）只核对**终态信封里的 pin**，即 SHA、大小和是否截断。
  - 通过后，run 的状态为 `COMPLETE_PENDING_RECORDER` 或 `FAILED_PENDING_RECORDER`。这一步完成占用释放；**不判定门槛，也不放行任何选择。**
- **第二段**（证据 readback，新的 action 类型 `task-evidence-readback`）：
  - **前提状态：** 目标条目的占用**已释放**，而且第一段的 readback 已把终态登记为 `terminal_by_readback`。这一点与现有的 `task-readback` 相反：后者要求目标仍有活跃占用（executor v13 第 667–673 行）。第二段不需要活跃占用，也不再做 reconcile，不改变占用状态，只在 policy 中登记一条证据条目。
  - **读取范围：** 只读取第一段已验收结果中登记的文件清单（路径、SHA、大小）。清单以外的文件一律不读。
  - **探测、VPN 与审批：** 与其他远端动作相同，都要先做；探测用完即被占用（`USED_BY.json`）。
  - **核对：** 每个文件的 SHA 等于第一段的 pin。
    - COMPLETE 的 run：steps 行数等于 actual_updates，每行带 32 个 batch 索引，第 0 步行与结果一致，没有 TRUNCATED；
    - FAILED 的 run：按下面的缺档表核对，`failure_class` 要有证据。
  - **结果：** 通过后为 `COMPLETE_ACCEPTED` 或 `FAILED_ACCEPTED`；否则为 `EVIDENCE_INCOMPLETE`，可以重新做一次证据 readback，但不重跑训练。
- **合法缺档表**（按失败记录中的阶段；第一段的 pin 集合说明了哪些文件存在）：

  | 失败阶段 | 第 0 步行 | steps 行数 | diagnostics |
  |---|---|---|---|
  | setup、flops_measurement | 可以没有 | 0 或文件不存在 | 可以不存在 |
  | step0_evaluation（例如第 0 步评估出现非有限预测） | **可以没有**（第 0 步行在评估成功后才写入，见 trainer v6 第 500 行） | 0 | 只有失败行，或文件不存在 |
  | training | 必须有 | 等于 last_completed_update，或再多一行失败步（按 artifacts v7 中 failure_row 的契约） | 必须有 |
  | finalization、worker_finalization、parent_acceptance | 必须有 | 等于 actual_updates | 必须有 |

  - 表中"可以没有"的文件不出现在 pin 集合中，属于合法缺档；
  - 表中"必须有"的文件不在 pin 集合中，或者有 pin 但第二段取不到、被截断、SHA 不符，都判为 `EVIDENCE_INCOMPLETE`；
  - 由此，第 0 步评估中出现的真实数值失败也能成为 Q-b 所需的 `FAILED_ACCEPTED`。
- **只有两段都通过的 run，才能用于：** E 的门槛判定、E-det 的比较、Q 网格的锁定、正式的学习率选择，以及确认失败类型。第二段不通过或无法取回时，该 run 记为"证据不完整"，不能当作通过。
- **记录器配额：** 320 MiB 是记录器的整体峰值配额（steps、diagnostics、快照合计）。回传按实际文件计算；第二段的封套上限按条数 × 实测大小 × gzip 与 base64 系数逐项计算，写进计划。
- **checkpoint 引用：** 每个学习率的最佳 V0 checkpoint 留在服务器上，SHA 和路径写入台账。

**C8 学习率选择工具：**
- 按 D4：有种子失败的学习率不可选；均值并列取较低的学习率；
- 输出完整性状态 `MISSING_REQUIRED_JOBS` 并列出缺失项，但**不**直接判 C1。C1 的判定在 B 评分阶段，按原文的优先关系进行（not_supported 的条件优先于缺失）。

**C9 写入包：** 与 v2 相同，另外加入判定口径与批次 E 的结果。

**C10 只读评估入口：** 见第二节第 5 条。

## 四、测试（全部在服务器上）

1. trainer v7 与 v6 同种子短跑逐位一致；显式 attention 生效。
2. run v16：没有诊断 variant、开记录器的正式请求能跑通；诊断批次的旧请求仍按旧规则被接受或拒绝。
3. artifacts v7：
   - 成功：有重缩放和无重缩放各一例；
   - 失败：五种 NUMERIC 各一例（loss、梯度元素、FP64 范数、更新后的参数或 AdamW 状态、V0 预测），以及 OTHER；`worker_finalization` 与 `parent_acceptance` 阶段；
   - 截断标记；
   - joint。
4. stage v18：
   - 沿用 stage v17 的 9 项；
   - 新增：参数化的 run 集合；21 条和 23 条上限；
   - NUMERIC 与 OTHER 都触发暂停，退出码 3 仍然重新准入；
   - 窗口截止；
   - 暂停之后，supervisor、readback、reconcile 一路走到释放占用。
5. boundary v16、codec v3、accept v15、C10：各自的接受与拒绝。
6. 工程入口与 `lock_q_grid_v1`：
   - Q-a 和 Q-b 两条路径；
   - 非稳定性结果不触发切换；
   - 有失败同时又有未定 run 时，判为 Q-b；
   - U 的批准来源缺失、不一致或处于待裁定状态时，拒绝开跑。
6b. 两段验收：
   - 只完成第一段的 run，不能参与门槛判定或选择；
   - 第二段：已释放的目标被接受；仍有活跃占用的目标被拒绝；清单外的文件不读取；SHA 不一致时拒绝；
   - 缺档表中每个阶段各一例（包括第 0 步评估出现非有限值、没有第 0 步行的失败，它能成为 FAILED_ACCEPTED），以及应有而缺失的文件判为 EVIDENCE_INCOMPLETE。
6d. `u_approval_check_v1`：正常路径（不是最小值、超出预算时拒绝）、待裁定路径（缺少裁定时拒绝）、无法确定时拒绝。
6c. E-det：同一墙钟窗口计算的吞吐（包括复审给出的 100 s / 240 s 反例）、重叠不足、时间戳缺失、逐位比较的判定（用合成数据，以及一次真实短跑）。C10：三种 checkpoint 类型的分类。
7. walk：用真实入口和策略副本，从 upload 走到 launch 再到 readback，走到 SSH 边界为止；先在 E 的计划上走一遍。

## 五、实现顺序

C2（trainer v7、run v16）→ C3 → 工程入口与 E 口径 → C4/C4b → C5 → C1 → C6 → C7 → C8 → C10 → C9。每一步都配测试；完成后连同 walk 证据一起送复审。
