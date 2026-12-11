# 训练前裁定单 v1（精简版）

**状态：DRAFT v1**（审查方起草；不批准任何事项；只做归类和落位，不新增要求或选项）。底稿：v0（`PRETRAINING_DECISION_SHEET_v0_DRAFT.md`，`a17c82673ffd31df441e6bba5bdf4830cfa39aada5cd26c2123a29e866c8dc5d`）。
**依据裁定（优先于其他来源）：** `cl98/RULINGS_2026-10-31_1811_cl98_scope.md`，SHA-256 `3479f038e4f3b2f734f839830e75afe9da782d54c22771daad6ede8a8eea6868`（下称「18:11」）。
**归类：** (a) 已定｜(b) 机械生成｜(c) T0/测试读数｜(d) 当前阶段不适用｜(e) 真正需要选择（只有这一类列入 §1）。

## 来源（2026-10-31 在设备上只读，用 `sha256sum` 实算；路径相对 `D:\Codex\2026-10-23\task-5`）

| 简称 | 文件 | SHA-256 |
|---|---|---|
| TPL | `cl94_ledger_a_entrypoint_rev\rev2\RUN_CONFIG_TEMPLATE_v2.json`（60 字段，52 个 pending；v0 引的是 rev1） | `a6bcef9c519e7712fd897f6bfecd816ebdd68467df1ee603ae675a77c2c3bbaf` |
| PLAN | `cl94_ledger_a_entrypoint_rev\rev2\SERVER_TEST_PLAN_CL94_v2.md` | `ab1b875d4d36a372d14b764db0481ca767e08afbb31cfbdfe31ecc67a6d75b03` |
| LAP | `cl94_ledger_a_entrypoint_rev\rev2\LEDGER_ADAPTATION_PLAN_A.md` | `4fc648cf00e204686699e795b2bcc502eb5356b6d9db17d607408bd8ed8af9c2` |
| ECFG | `cl94_ledger_a_entrypoint_rev\rev2\src\entry_config.py` | `bd0187dbfc25123179bb0cf9d92fb6a2a0c391aa45fbc71535224948e12fb1ad` |
| TE | `cl94_ledger_a_entrypoint_rev\rev2\src\train_entry.py` | `16470f4785b3cd84c61219e4cbb7af9218310724f683b8c81d2074496d0fbfc8` |
| EDR2 / EDR1 | `cl94_ledger_a_entrypoint_rev\ENTRYPOINT_DEVIATION_REGISTER_v2_DRAFT.md` / `cl89_training_entrypoint\ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md` | `43c74da9229a2fa7f6ece1900b4d2e8023aac661188f782b36ef2cd107dc6d43` / `153c3cd77614d2568a9920336b86257906e6945f40b2983f06d3c2795fa79b34` |
| CSL | `task_D_v0_27_production_contract\operations\production_bundle\C\cross_stage_ledger.py`（第 211 行已核；另有多份同名副本未逐一核） | `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f` |
| R1338 | `cl94_ledger_a_entrypoint_rev\RULINGS_2026-10-31_1338_cl94_values.md` | `2137d1143dedb186b5c4c5f2d783f1b3688e30fdd774a2ce2a676423f6cf3f0b` |
| R1859 | `cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` | `2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406` |
| R1403 / R1417 | `cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` / `..._1417_closeout.md` | `d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca` / `5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53` |
| R1020 | `cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md` | `ebafd90f35f3a0ba939c3df5430a28568e9b1e32c2cc851a2c0ba45ee6e35166` |
| DT | `cl93_registration_fill\DEPENDENCY_TABLE_v5_DRAFT.md` | `c39cb8cff17951859c4f6a2d6e177e10a94572f8d4504aadfa394bc2f89fc766` |
| CDP | `cl93_registration_fill\CONFIG_DECISIONS_PENDING_v4_DRAFT.md` | `a7a8ce0e52c8f29a470cd517a48decb4bfbce84fe82e46819ab670ad04b373d0` |
| CHA | `cl93_registration_fill\CANDIDATE_HISTORY_AUDIT_RECORD_v5_DRAFT.md` | `c3a33271cbb5807fbe76354ba39d15f3c87125d51e7e38886bade23f34eff8cd` |
| SO3 | `cl91_pretraining_plan\STAT_DECISION_OPTIONS_v3_DRAFT.md` | `cb089422ab2a9605572d117ac505cb4879dc77e9083cbbb68641a6e06716f234` |
| CL | `plan_2026-10-31_first_training\FIRST_TRAINING_CHECKLIST_v1.md` | `9853633e71aefa0d0eac78006174c2902aaa0c5ff0b32f8b91850e06a972e051` |

只按 v0 转引、本次未重读：R1552、R1039s、R1047、R1057、R0948、7A、SGR、TSF（SHA 见 v0 来源表）。

---

## §1 需要你选择（只列 (e) 类）

**T0＋T1 申请不需要本表任何一项**：18:11 第 24 行规定 `--stop-after imports` 只校验环境与源码绑定，这些字段都属 (b)/(c)。T1 是否初始化 CUDA、环境变量白名单及取值，按 18:11 第 26 行随 CL98 申请集一并提出，本表不重复列。

| 编号 | 事项 | 选项（源文件已有） | 建议（出处或[审查方建议]） | 用于 | 依赖 |
|---|---|---|---|---|---|
| S1 | 测试输入子集（选定后，`train_roots`、`frozen_h_manifest`、`frozen_root_record` 机械生成） | 约束：只用已验收批次的小子集，不读 0001，不读 dev（PLAN L15、L45）；具体批次：未找到 | [审查方建议] 选一个在 TSF 中 token、终态、`0.h5`/provenance SHA 均已登记的已验收批次。理由：T3 的 `check_read_binding` 要核实际字节 SHA | 测试申请（T2–T6） | TSF 登记值 |
| S2 | 测试写域根路径（选定后，`output_dir`、`exp_name` 机械生成） | CDP L17 候选：固定绝对目录 `P/runtime/train_autobot_v1/<seed>/`，不用 Hydra（草稿，非裁定） | [审查方建议] 采用该候选形式，测试写域单独设子目录；配置文件放在输出根外（PLAN L53）。理由：每个运行身份要一个新根和一次预占（EDR2 #7） | 测试申请 | D0 |
| S3 | 数据加载：`strategy`、`train_shuffle`、`drop_last`、`load_num_workers` | `strategy`：单卡 `auto` / 上游 `ddp`（CDP L21）；`train_shuffle`：上游未传（train.py 第 42–44 行）；`drop_last`：上游 False；`load_num_workers`：上游 0，CDP L22「可沿用 0」 | `strategy=auto`（CDP L21 候选，S2B 冒烟做法；1338 第 13 行定单 GPU）；`load_num_workers=0`（CDP L22）；[审查方建议] `train_shuffle=false`、`drop_last=false` 按上游。理由：顺序已由 `base_dataset` 第 528 行加种子决定，用上游值可以少登记一项偏离 | 测试申请；正式前随 T7 复核 | 决定 T3/T4 的采样记录（DT #23）；workers>0 时 T5 要加一条运行（PLAN T5） |
| S4 | Trainer 显式参数：`precision`、`float32_matmul_precision`、`profiler` | `precision`：上游未传（取 Lightning 缺省，CDP L38）；`float32`：highest/high/medium，上游 medium（EDR1 #9）；`profiler`：none/simple，上游 simple（EDR1 #8） | [审查方建议] `precision` 显式写 Lightning 2.x 未传时的缺省值（凭记忆为 `32-true`，以 T0 读到的解析链为准；T2 回读不符即停，EDR2 D-35）；`float32=medium`（上游值，严格确定性由 D-17 保证，不靠这个字段）；`profiler=none`（T2–T6 判据不用 profiler 输出，还能少一处输出路径，`simple` 是否写文件未核） | 测试申请 | T0 解析链 |
| S5 | `segment`（段长、样本索引文件及 SHA、比对点）、T6 里程碑设置 | 源文件只规定须写定（PLAN L49；R1403 L10「预先固定的小规模训练段」），未给值 | 无源文件建议。由 CL98 申请集按 T4–T6 判据提出具体值 | 测试申请 | S1 |
| S6 | 预算：每个运行身份的 `budget_reservation_bytes` 及五个子项（save_hard_limit、log、recovery_copy、failure_retention、verification reserve） | 无值。约束：合计 ≤ 17,179,869,184 B 减阶段已有计费（PLAN L44、§4）；硬限不得取一次实测值当上界（TPL L820 source） | 无源文件数值。由 CL98 申请集逐运行列出 | 测试申请 | D0；T4 实测 checkpoint 大小只作参考（PLAN T4） |
| S7 | `fixed_overhead_bytes`（阶段 `autobot_training`） | 语义按 18:11 第 30 行：阶段级、不包含在任何预占或结算中的固定开销；不照搬 4 GiB。账本接受 0（CSL 第 211 行只拒绝 `fixed < 0 or fixed >= cap`） | **0**（LAP L62「计划建议 0」；18:11 第 30 行）。源文件中可能属于阶段级的对象：D0 部署的测试代码目录（PLAN L29），以及放在输出根外的配置和申请文件（PLAN L53）。源文件都没有说明它们是否计入本阶段；不计入就取 0，计入就填 D0 时实测的字节数 | D0 / 测试申请（18:11：随提示一次审定） | D0 |
| F1 | STAT 描述性分析：2A/2B/2E 纳入哪几项及实现规格；日级区间展示还是不展示 | 2A/2B/2E（SO3 L28–30，R1039s L34「候选敏感性」）；日级区间：展示（只标明假设与用途）/ 不展示（SO3 L77） | 无源文件倾向。约束：不能一边写「正式推断关闭」，一边把日级区间当正式总体结论（SO3 L77） | 正式训练前 | §2 |
| F2 | STAT：confirmation 完整报告规则文本；另审边界的措辞 | 报告：SO3 L40、L66 已有底文（见 §2）。边界：SO3 L61「只能收窄」；18:11 第 33 行只写「本阶段不选择开门方法」 | [审查方建议] 照用 SO3 L61 原文，再加 18:11 第 33 行的三条「不得自动开门」。理由：这两处都已有文字，合起来不需要新增规则（另见 §5 X-2） | 正式训练前 | — |
| F3 | 评分/参照定义层（A-08）中未定的部分：指标、比较和停止判据 | 未找到。已定部分见 §4（a） | 无 | 正式训练前（R1020 L23） | A5 |
| F4 | 门 1 的四项：契约第 15 行 `eligible` 语义（A-04）；dev 侧 `eligible` 写法（A-05）；`window_id` 格式（A-06）；dev (a) → `h5_identities` 转换规则（A-07） | A-04：改契约措辞 / 补规则（7A L97）；A-05：沿用 7A v2 做法（7A L70）；A-06：保留现格式 `recording\|ts\|track`（7A L73）；A-07：未找到 | 无 | 正式训练前（DT L38） | 门 1 |
| F5 | 门 2 的两项：是否采用 R14-r2 及 L1/L2（A-02）；T 是否 ⊆ 2,915，T 的登记来源（A-03） | A-02：采用 / 不采用（CHA L131）；A-03：未找到 | 无 | 正式训练前（CL L28 列入第 5 项） | 门 2 |
| F6 | 正式学习率是否随 batch 缩放（A-24） | 不缩放（CDP L30，草稿候选）/ 缩放 | 无裁定。测试阶段已定为不缩放（1338 第 14 行） | 正式训练前 | T7 正式 batch |
| F7 | `preregistered_recovery_reasons` 的内容（A-39） | 未找到。R1417 第 19 行要求预先规定恢复理由，不得依据 dev 分数改选分支 | 无 | 正式训练前（测试配置中保持待定，PLAN L51） | — |
| F8 | checkpoint 与恢复的三项：RNG 范围、恢复 hash 组成、cgroup 内存上限（A-36） | RNG 与 hash：EDR1 D-19/D-20 已按最严实现，EDR2 D-20 列了排除项，仍「待裁定」；cgroup：未找到 | [审查方建议] T5 按现有实现测试，正式前再据 T5 结果定稿。理由：T5 测的就是这套实现 | 正式训练前 | T5 |

合计 15 项：测试申请 7 项（S1–S7），正式训练前 8 项（F1–F8）。

---

## §2 STAT 门（默认关闭路线）

**已选路线（写入有效记录，不再写「如采用」）：** 正式总体推断默认关闭（18:11 第 32–33 行；R1552 L29；1338 第 16 行「当前选择"正式推断默认关闭"的准备路线」）。随之确定的几点：
- 本阶段不选择开门方法；不用数值阈值 c 开门；未校准的 3A 不可用。「未发现不稳定」「敏感性一致」「D2 未检出依赖」都不能自动开门（18:11 第 33 行）。
- 已删除的开门选择：v0 A-09 的 A/B 路线、A-10 的方法规格与验证计划、A-11 的 c 及其确定方法，见 §4 (d)。不为关闭状态增加验证实验（18:11 第 35 行）。
- 继续有效的既有裁定：诊断只负责关门、降级或另审（R1039s L42）；3B 只在 development 执行（R1047 L26）；4A 冻结，4B 不采用（R1039s L45）；DE_max 统一 family，8 个值逐项报告（R1047 L23–25）；0.512 不是训练否决阈值（R0948 L63–66）；D2 在训练后、7b 放行及 confirmation 开放前完成并签字（R1020 L11）。
- **关闭不等于签字**（18:11 第 35 行；CL L29：须登记为「默认关闭及另审边界」）。训练前登记还须写清：默认关闭、已有依赖风险、描述性结果的边界及另审要求（1338 第 16 行）。

**签字前还须写定的三项（现有底文）：**
1. **描述性分析怎么做。** 底文：SO3 L66「正式推断门关闭：主结果为点估计、§2 敏感性与范围，按补登记 §5.4 的用语规则逐项写，不写『没有效果』」；SO3 L19 引补登记 §5.2「推断门保持关闭，需要另审分组或收窄为描述」。要选的是纳入哪些敏感性分析，以及日级区间是否展示（§1 F1）。选定后，实现前须明确：城市权重与跨城市重抽、保持日等权目标、四参数共用重抽索引、退化处理（SO3 L28–29；R1039s L36）。2E 不是置信区间（SO3 L30）。
2. **confirmation 完整报告规则。** 底文：SO3 L40「开封后按预先冻结的报告规则完整展示主结果与 §2 敏感性；不执行任何诊断规则，不依据结果选择方法、临时改门或改报告方式」；SO3 L66 的用语规则。逐项清单（具体报告哪些量）在所读文件中未找到，须写成文本（§1 F2）。
3. **未来另审的边界。** 底文：SO3 L61「另审须在 confirmation 开放前完成，且只能收窄，不得据 D2 结果挑选开门方法」；SO3 L55（不可计算或模糊时门保持关闭，不进入「挑一种可通过方法」的流程）；1338 第 16 行「不允许看到 D2／confirmation 结果后挑选能开门的方法」；18:11 第 33 行的三条。措辞待定（§1 F2；§5 X-2）。

**D-dev 诊断定义（§3.1–3.3）：** SO3 L77 仍把它们列为训练前冻结项，18:11 没有删去。D2 仍须执行并签字（R1020 L11）。[审查方建议] 照 SO3 L42–55 原文登记，不新增选择，并注明 c 未设定，因此 3A 不可用（SO3 L71；18:11 第 33 行）。理由：先冻结定义，防止看到 D2 结果后再改。

---

## §3 A5 补齐（只引既有裁定，不重新裁定）

- **总体（已定）：** 「训练前须批准 A5 的总体、覆盖规则和缺口处置方案，明确保持登记总体，不用现有 H5 的交集替代」（R1020 L16）。A5 原文：「支持登记"保持协议评估总体、缺失属于覆盖问题、实现路径待定"，不批准任何补写或总体缩减」（R1859 L39，经 CHA L52 转引）。「dev H5 中缺失的评分资格 ego 是覆盖问题，不缩小评估总体」（CHA L60）。
- **缺口处置方案（由既有裁定组成）：**
  - 方向 B1：「优先补齐，保持冻结锚点范围内的 T＝2,915」；「不支持……直接把总体缩成 2,132」（附言 86 第 24–26 行，经 CHA L72–73 转引）。缩为 2,132 的做法用户原文不支持（CHA L81）。
  - 条件：「后续方案须证明：只改变缺失 ego 的目标入选，不顺带改变上下文 agent、坐标、时间切片或输入预算；旧、新两源身份不重复，合并后恰好覆盖名单；原 dev-v1 的残留验收也要闭合。本次不批准实际补写」（CHA L74）。`only_train_on_ego=True` 只是候选实现（CHA L78）。
  - 未闭合时：「缺口未解决时，不得把局部结果当成完整总体结果」（R1020 L18）。
- **783 个缺口登记（事实已在 CHA 附件 A）：** T 2,915，H 2,132，T∖H = R∖H = 783（CHA L91–95，来源 `R2_SUMMARY.json` `8f7e36ec…`）；分类 FILTER_SILENT 769、EXCEPTION_IN_NATIVE_LOG 14（CHA L102–103）；描述用收窄措辞「783 项均满足冻结过滤器中 VEHICLE 且 moving_distance＜2 m 的拒绝条件，与该过滤机制一致」（CHA L110）。独立确认：「v0.85：保留，对全部 783 项确认，不只 769 项」，现有计数不等于独立确认（CHA L147–148），确认外壳未运行。
- **dev-v1 状态：** CLOSED_RESIDUAL `9e73a61c…`，残留验收未做（CHA L79、L154；L260 注：「待裁定」的时点已被 DT 17a 取代，「未做」仍成立）。时点：「直接引用 C-12，不再列为"时点待裁定"」（DT L33 引 1039 第 14 行）。残留文件「继续隔离、保留并计费；这不等于接受其内容」（DT L34 引 1039 第 15 行）。
- **后续验收条件：**
  - 不阻塞训练启动的条件：「在 A1 的无 dev 训练入口通过验收、训练数据完整冻结且其余训练门通过后，B1 实际补写、独立过滤确认和 dev-v1 残留验收可以尚未完成，不单独阻塞训练启动」（R1020 L17）。
  - 闭合时点：「必须在使用相应 dev 产物作正式评分、dev-best 选择、D2 或 headroom 分析前闭合」（R1020 L18；DT L22 第 6 行乙层）。
  - 闭合内容：CHA L74 的三项证明、v0.85 对全部 783 项的确认（CHA L147）、dev-v1 残留验收（实际验收另批，DT L33）。
  - 冻结记录分列「训练数据冻结」和「dev 评估产物待闭合」（R1020 L20）。
  - 残留验收自身的具体判据：所读文件中未找到（CHA L154 引 CL84_REPORT 第 251 行，未读）。
- **落位：** 以上作为门 2 的 A5 甲层文本登记，补上 CHA L163 批准项缺的「缺口处置方案」一项（即 v0 E-07）。签字仍属门 2。

---

## §4 落位清单（(a)–(d)）

### (a) 已定（字段 14 项 + v0 A 节 6 项）
| 字段 / 事项 | 依据 |
|---|---|
| `stage_name`=autobot_training；`stage_test_cap_bytes`=17,179,869,184 | 1338 第 6–8 行（TPL L28、L43） |
| `approved_environment_exceptions`=[] | 用户 16:35 第 2 项（TPL L73） |
| `max_epochs`=100（E-06 收口） | R1859 第 44 行，SHA `2a9855f7…`。CDP L29「取上游值 100 的裁定原文未找到」被此来源取代（18:11 第 38 行）。服务器解析值由入口核：`resolve_model_config` 不等于 100 即拒绝（TE L134–135；测试 `test_max_epochs_must_be_100`、`test_resolved_max_epochs_checked`，ECFG L207–208），在服务器上随既有测试执行 |
| `remove_outliers`=false；`num_sanity_val_steps`=0；`checkpoint_monitor`=null；`seed_policy` | 协议 L60；1357 第 10、14 行；R1859 第 45 行（TPL L287–332） |
| `run_phase`：测试 `server_test`，`formal` 一律拒绝 | PLAN L42；ECFG L26 |
| `accumulate_grad_batches`：测试 = 1 | 1338 第 13–14 行（正式值随 T7） |
| `train_batch_size`：测试 = 1 | 1338 第 13 行（正式值见 (c) T7） |
| `lr_scale_with_batch`：测试 = false | 1338 第 14 行（正式见 §1 F6） |
| `seed` = 20261006 | R1859 第 45 行；测试只能取该值（PLAN L51）；首训同（CL L11） |
| `accelerator`：T4–T6 = gpu | 1338 第 13 行「单 GPU」（T2 见 (b)；T1 随 CL98） |
| A-01 A5 甲层 | 见 §3 |
| A-09 开门路线 = 默认关闭 | 18:11 第 32–33 行 |
| A-25 测试 batch | 1338 第 13 行 |
| A-28 `remove_outliers` 写入方式 | 字段固定 false，入口显式写入（EDR1 #11；ECFG） |
| A-30 early stopping 其余写法 | 固定 100 epoch（R1859 第 44 行）；依赖验证指标的早停已排除（1357 第 10 行） |
| A-38 v0.68.1 §7 五项 | 规则层已有用户支持（R1859 L43–49；v0 写「未找到」，予以更正）；第 5 点所列 RNG、绑定、恢复、预算、GPU 外壳属待实现，由 (c) 各测试和 §1 F8 承接；签字随门 3 |
| 评分/参照定义层中已定的部分（A-08 的一部分） | 参照 CV/K=6（R1859 第 46 行）；评分规则（第 47 行）；#17/#18（R0948 L56–61）；全帧判据 D1（CHA L65） |

### (b) 机械生成（字段 17 项 + v0 A 节 7 项）
| 字段 / 事项 | 规则 |
|---|---|
| `run_identity` | 每个 T2–T6 运行一个身份 = 一个新根 = 一次预占（ECFG L193） |
| `test_application` | CL98 生成的申请文件的 SHA（PLAN L43） |
| `entry_code_sha256` | D0 部署到测试代码目录（0444）的入口文件 SHA（PLAN L29） |
| `train_roots`、`frozen_h_manifest`、`frozen_root_record` | 测试：由 §1 S1 的子集和 TSF 登记值生成；`max_data_num`=null（全部），入口拒绝小于 \|H\| 的值。正式：取自签署后的训练集冻结记录 |
| `approved_verification_rule_version` | = 入口实现的版本字符串 `cl94-crossroot-v1`（EDR2 D-33；须精确一致） |
| `first_seed_lineage_sha256` | 首训种子 20261006 填 null（TPL L368）；测试中保持待定 |
| `output_dir`、`exp_name` | `output_dir` = 写域/<run_identity>（EDR2 #7 一个身份一个新根）；[审查方建议] `exp_name` = run_identity。理由：入口只把它记入运行记录 |
| `debug` | 用 GPU 的运行须为 False（CDP L20，依据上游 train.py 第 52–58 行）；[审查方建议] T2 也取 False。理由：与 T4–T6 的配置差异最小 |
| `accelerator`（T2 取值；字段已计入 (a)） | 须保证本步不做 GPU 计算（PLAN L89）→ cpu |
| `use_cache` | 入口不走预处理分支（EDR1 #2、#14）。`strategy=auto` 时读 H5 必须为真（CDP L28）→ true |
| `cache_path` | 使 `cache_path/<dataset>/<phase>/file_list.pkl` 指向绑定的 H5 目录（CDP L25；入口启动前核） |
| `logger` | 实现只接受 `none`（ECFG L251；EDR2 #4） |
| `multistep_lr_adapter` | 实现只接受 `none`（ECFG L258）；服务器 torch 若报错，T2 即停，另行裁定 |
| `learning_rate` | 不缩放时必须等于上游 0.00075，否则入口拒绝（TE L138–139） |
| `coverage_declared` | 照抄 R1403 第 12–14 行和 PLAN T4 判据所列的比对项 |
| A-16 debug；A-20 cache_path；A-21 max_data_num；A-23 use_cache；A-31 logger；A-33 MultiStepLR | 同上 |
| A-37 入口偏离 #1–#14 | 逐条落到对应字段：#1→S3；#2→use_cache/cache_path；#4→logger；#8、#9→S4；#10→adapter；#13→S3；#14 不适用。登记本身随门 3 签字 |

### (c) T0 / 测试读数（字段 12 项 + v0 A 节 3 项）
| 字段 / 事项 | 读数来源 |
|---|---|
| `interpreter_path` | T0 读取，T1 核实际启动方式（TPL runtime_unverified） |
| `site_pth_bindings` | T0：purelib 及四个 `.pth` 的 SHA（1338 第 11 行已接受这四个） |
| `bound_import_sha256` | T0 读取后写定，缺口不在本地补值 |
| `upstream_config_yaml`、`method_yaml`、`unitraj_root`、`bound_source_sha256` | T0（PLAN L48） |
| `required_process_env` | 按 T0 读到的 torch/CUDA 版本及其文档核定（R1403 第 9 行）；名单与取值随 CL98 申请集一次审定（18:11 第 26 行） |
| `devices` | 规则：只含一个已绑定 GPU ID 的列表（1338 第 13 行；PLAN L37）；ID 取启动前的 `nvidia-smi` 确认 |
| `ledger_endpoint` | D0 部署结果 |
| `parent_roots`、`verification_roots` | T5/T6 中父运行的产出根 |
| A-29 checkpoint 保存参数 | T2（`enable_checkpointing` 的实际行为、`checkpoint_callbacks`）、T5 |
| A-34 optimizer 缺省 | T0（torch 版本下 Adam 的缺省值） |
| A-35 实际采样顺序与曝光 | T3/T4 的 sampler 记录（S3 定值之后） |
| 其他：正式 `train_batch_size`、devices、资源 | T7（CL L27） |
| 其他：CDP #8 验证循环 | 方向已定（附言 L21、L23），已实现（EDR1 D-18）；T2 核 |
| 其他：CDP #26 / DT #15 A1 成立证据 | T4 重复性；无 dev 依赖的访问证据（R1403 第 17 行）；T8 |
| 其他：CDP §2 最终解析值 | T2 的 `trainer_resolved` 事件（PLAN T2） |

### (d) 当前阶段不适用（字段 1 项 + v0 A 节 5 项）
| 字段 / 事项 | 理由 |
|---|---|
| `formal_stage_cap_bytes` | 只在正式阶段使用，测试配置中填写即被拒绝（PLAN L51）；正式前按试跑实测体积另定（1338 第 9 行） |
| A-10 开门方法规格与验证计划 | 18:11 第 33、35 行：本阶段不选择开门方法 |
| A-11 数值阈值 c | 18:11 第 33 行：不用 c 开门；未校准的 3A 不可用 |
| A-22 `starting_frame` | 读 H5 分支不使用（CDP L27） |
| A-26 `eval_batch_size` | A1 不构建验证集（EDR1 D-18）；事后评估另定（CDP L32） |
| A-27 `load_data_workers` | 入口不走预处理分支（EDR1 #14） |

---

## §5 未被 18:11 解决的源文件不一致

18:11 已收口：E-01（当前模板为 60 字段、52 个 pending，18:11 第 40 行）、E-04、E-06、E-07（由 §3 补齐）。旧文字的注记留到相应记录修订时补。

- **E-02** B1 是否与训练并行：CDP L8、CHA L82 仍写「待裁定」，实质已由 R1020 L17 定下；CHA L264 把它列为范围外，没有加替代注记。
- **E-03** 冻结记录分列：R1020 L20 要求分列，TSF L304 仍写「本次未做」。
- **E-05** `accumulate_grad_batches`：TPL L58 的 stage 写「L」，但值待定、来源写「由测试申请写」，与 S 类定义不符。
- **E-08** 标题版本与文件名不符：CHA 标题 v2 / 文件名 v5；TSF 标题 v1 / 文件名 v5。
- **E-09** CDP L65、L75–78 仍指向 `freeze\…v1`、`records\…v1` 的旧路径。
- **X-1（新）** DT L29 第 13 行「短段测试批大小未批｜开放」和 CL L27「测试批大小（行 13）」与 1338 第 13 行「每设备 batch_size=1」不一致；后者较新。
- **X-2（新）** 另审边界：SO3 L61 写「只能收窄」，18:11 第 33 行写「本阶段不选择开门方法」，两处对将来能否另审开门的表述不同（见 §1 F2）。
