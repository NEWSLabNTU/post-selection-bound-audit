# 首训清单第 5、6 项：训练前待裁定事项汇总单 v0

**状态：DRAFT**（审查方起草；只汇总源文件已有内容，不批准任何事项，不新增要求或选项。行号均为下列文件的实际行号，2026-10-31 在设备上只读核对。）

**范围**：`FIRST_TRAINING_CHECKLIST_v1.md` 第 28 行（第 5 项）、第 29 行（第 6 项）。

## 来源（SHA-256 由 `sha256sum` 在设备上实算）

| 简称 | 文件（相对 `D:\Codex\2026-10-23\task-5`） | SHA-256 |
|---|---|---|
| CL | `plan_2026-10-31_first_training\FIRST_TRAINING_CHECKLIST_v1.md` | `9853633e71aefa0d0eac78006174c2902aaa0c5ff0b32f8b91850e06a972e051` |
| R1552 | `plan_2026-10-31_first_training\RULINGS_2026-10-31_1552_baseline.md` | `0f50db412e0c5f96e7f272f126196e010810e98eb9f24f43b91bfadf2f94f0ca` |
| DT | `cl93_registration_fill\DEPENDENCY_TABLE_v5_DRAFT.md` | `c39cb8cff17951859c4f6a2d6e177e10a94572f8d4504aadfa394bc2f89fc766` |
| CDP | `cl93_registration_fill\CONFIG_DECISIONS_PENDING_v4_DRAFT.md` | `a7a8ce0e52c8f29a470cd517a48decb4bfbce84fe82e46819ab670ad04b373d0` |
| TPL | `cl94_ledger_a_entrypoint_rev\rev1\RUN_CONFIG_TEMPLATE_v2.json` | `3cff28252fef66cdac131671272075059de0121455f826828e07171a4d03bdef` |
| SO3 | `cl91_pretraining_plan\STAT_DECISION_OPTIONS_v3_DRAFT.md` | `cb089422ab2a9605572d117ac505cb4879dc77e9083cbbb68641a6e06716f234` |
| R1039s | `cl91_pretraining_plan\RULINGS_2026-10-31_1039_stat_options_C15.md` | `ea140c59289b9d40e41bc8b0687294eacc8e5fda8a114347ec976bf4946e19b0` |
| R1047 | `cl91_pretraining_plan\RULINGS_2026-10-31_1047_stat_v1_review.md` | `daaa18f345533c43ec01093cc424fba8741f902d87290f6941e73480df614d4c` |
| R1057 | `cl91_pretraining_plan\RULINGS_2026-10-31_1057_stat_v2_review.md` | `32bf699f4f2811a8f9e62c44e0b1b09329ea21b0f88d80d28fa19a8fa3c3afe6` |
| SGR | `cl93_registration_fill\STAT_GATE_RECORD_v4_DRAFT.md` | `ba030fcb9a66467f90115bc136bb6b6bfa3129986ba54c36ce2fd68132f911cf` |
| 7A | `cl93_registration_fill\SEVENA_REGISTRATION_v2_DRAFT.md` | `253eecc732368041ba8dba3be3b163ed72936c32051947ef139aafc7b7d0c0ac` |
| CHA | `cl93_registration_fill\CANDIDATE_HISTORY_AUDIT_RECORD_v5_DRAFT.md` | `c3a33271cbb5807fbe76354ba39d15f3c87125d51e7e38886bade23f34eff8cd` |
| TSF | `cl93_registration_fill\TRAINING_SET_FREEZE_v5_DRAFT.md` | `2ce0f9167c816934389482618fb0ff1cd6edce2ba1c009e53288f8fc7795a0fc` |
| R1020 | `cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md` | `ebafd90f35f3a0ba939c3df5430a28568e9b1e32c2cc851a2c0ba45ee6e35166` |
| R0948 | `cl93_registration_fill\RULINGS_2026-10-31_0948_conflict_rulings.md` | `f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe` |

DT 行号对照（表行号 → 文件行号）：#4→L20，#5→L21，#6→L22，#7→L23，#8→L24，#9→L25，#15→L31，#16→L32，#20→L38，#21→L39，#22→L40，#23→L41，#26→L44。CDP §1 第 n 键在文件第 16+n 行。

未读、只被转引的文件（如 1859、1357、1403、1417、附言 86、v0.68.1、ERRATA_BRIDGING_RECORD、`cl93\RULINGS_..._1039_C15.md`）：本单只按上表文件的转引写，不核其原文。

---

## A. 训练前必须裁定

「何时」一栏按源文件写；CDP「阻塞 GPU 试跑：是」记作「GPU 试跑前（并属门 3 训练前）」，依据 CDP L77「§1 全部"待核 / 待裁定 / 待试跑"项」属门 3。

### A.1 门 1 / 门 2 的定义与总体

| 编号 | 事项 | 当前状态（出处） | 可选项（仅源文件已有） | 源文件已有建议或倾向 | 何时决定 | 依赖 |
|---|---|---|---|---|---|---|
| A-01 | A5 甲层：总体、覆盖规则、缺口处置方案（DT #6 甲层） | 待定：「开放；依赖分工已定，方案未批准」（DT L22 现状）；CHA L69「实现路径待定」 | 实施方向 B1（用户选定方向，不是已证明方案，CHA L76–80）；(i) 缩为 2,132：「用户原文不支持」（CHA L81）。方案文本本身：未找到 | 方案必须含：保持登记总体、不用现有 H5 交集替代；登记 783 个缺口、dev-v1 未验收状态及后续验收条件（R1020 L16） | 训练前（训练批准；DT L22；CL L28） | 门 2 签字（C 节）；乙层（B1 补写、独立确认、dev-v1 残留验收）按 R1020 L17–18 后置 |
| A-02 | R14-r2 是否采用及 L1 / L2（DT #22） | 待定：「开放」（DT L40）；CHA L131「待裁定」 | 采用 / 不采用（CHA L131）；敏感性数据（CHA L123–125，「不是判定」） | 无 | DT L40 阻塞栏只写「待裁定」，未写节点；CL L28 列为第 5 项尚缺 | CHA 附件 A；门 2 |
| A-03 | T 是否 ⊆ 2,915 冻结锚点；T 的登记来源（DT #22） | 待定（DT L40；CHA L158；7A L60「T 的登记来源仍待裁定」） | 未找到 | 无 | 同 A-02 | 门 1（7A C2.1）、门 2 |
| A-04 | 7a 契约第 15 行 `eligible` 语义如何对齐（DT #20） | 待定（DT L38「开放」；7A L97） | 改契约措辞 / 补规则（7A L97） | 无（7A L97：1859 第 70 行「未裁定如何对齐」） | 训练批准（门 1；DT L38） | 门 1 签字 |
| A-05 | dev 侧 `eligible` 写法（DT #20） | 待定：「原文存在但与登记文本有差异」（7A L70；C-02、C-03） | 7A v2 现行做法：dev 为 dev 名单成员（7A L70）；其他：未找到 | 无 | 训练批准（门 1；DT L38） | A-04 |
| A-06 | `window_id` 格式（DT #20） | 待定：「未改（提示未列入），仍待裁定」（7A L73） | 现格式 `recording\|ts\|track`（7A L73，未改）；其他：未找到 | 无 | 训练批准（门 1；DT L38） | — |
| A-07 | dev (a) H5 身份集转成工具 `h5_identities` 输入的规则 | 待裁定（7A L59） | 未找到 | 无 | 源文件未写明节点；属 7A 批准项 C2（7A L123） | 门 1 |
| A-08 | 评分 / 参照定义层冻结：评分总体、帧范围、有效性规则、指标、参照算法及参数、比较和停止判据（DT #16 定义层） | 待定：「开放；三层依赖已定，三层都未完成」（DT L32） | 未找到（已定部分见 D 节：#17、#18 规则，D1 全帧判据） | 「不能等模型结果出来再选参照或改阈值」（R1020 L23）；#20 参照算法与参数训练前定（R1020 L27） | 训练前冻结（训练批准；DT L32；R1020 L23） | 实现层、结果层后置（R1020 L24–25；CL L28） |

### A.2 门 4：训练前统计决策（DT #9；SO3）

| 编号 | 事项 | 当前状态 | 可选项 | 源文件已有建议或倾向 | 何时决定 | 依赖 |
|---|---|---|---|---|---|---|
| A-09 | 正式推断开门路线 | 待定：SO3 L59「[待裁定]」；DT L25「开放；具体方法未批准」；R1057 L30「方法、阈值、验证运行和训练仍未批准」 | A 路线：经批准的依赖近似（SO3 L63）；B 路线：采用并验证适用于目标依赖结构的方法（SO3 L64）；训练前未选定 → 登记「默认关闭」及另审边界（SO3 L61） | SO3 L63「[推断] 目前的审计结果……使这条路线（A）的举证负担较重」（审查方推断，非裁定）。另见 E-04 | 训练前冻结（SO3 L61、L77；R1047 L29） | 若采用默认关闭，须登记为「默认关闭及另审边界」，不得写成 STAT 已通过（CL L29）；R1552 L29 |
| A-10 | 所选路线的具体方法规格与验证计划（或默认关闭的另审边界） | 待定（SO3 L61、L77） | B 路线示例：双向聚类稳健推断（SO3 L64）；其余：未找到 | 无 | 训练前冻结（SO3 L77）；方法验证须在 confirmation 开放前完成（SO3 L80） | A-09；验证仅 CPU、另批（SO3 L73）；B 路线若改主区间方法须另行修订补登记（SO3 L85） |
| A-11 | 是否采用数值阈值 c；c 的确定方法 | 待定（SO3 L51、L71） | 用数值 c：校准与独立验证须在应用 D2 前完成并冻结数值（SO3 L71）；不完成 → 3A 不可用，按 3.3 门保持关闭（SO3 L71） | c 的目标须针对 DE_max，不套用单个设计效应阈值（SO3 L51、L71；R1047 L30） | 确定方法：训练前（SO3 L77）；数值：应用 D2 前（SO3 L78） | 合成验证另批（SO3 L73） |
| A-12 | §2 敏感性实现规格（2A、2B、2E） | 待定：「保留为候选敏感性方案，暂不批准为正式推断方法」（R1039s L34） | 2A 车辆标识聚类重抽、2B 日期聚类重抽、2E 留一影响度范围（SO3 L28–30） | 实现前须明确：城市权重与跨城市重抽、保持日等权目标、四参数共用重抽索引、退化处理（SO3 L28–29；R1039s L36） | 训练前冻结（SO3 L77） | — |
| A-13 | confirmation 的完整报告规则 | 待定（SO3 L77） | 未找到 | SO3 L40：开封后不执行诊断规则、不据结果选方法或改报告方式 | 训练前冻结（SO3 L77） | A-09 |
| A-14 | 日级区间的展示方式 | 待定（SO3 L77） | 展示（只标明假设与用途）/ 不展示（SO3 L77「若展示」） | 不能同时写「正式推断关闭」又把它作为正式总体结论（SO3 L77；R1039s L41） | 训练前冻结（SO3 L77） | A-09 |

注：DT #9 的关闭证据要求统计决策草稿写清四项——已有依赖风险如何限制正式推断、推断／敏感性方案、D2 什么结果关闭总体推断或触发另审、何时最终冻结——再经用户批准与登记（DT L25；R0948 L66）。A-09 至 A-14 即 SO3 对这四项的待定部分；已定部分见 D 节。

### A.3 门 3：配置取值（按 CDP 键；对应模板字段见 B 节）

| 编号 | CDP 键（行） | 当前状态 | 可选项 / 候选（源文件） | 倾向 | 何时 | 依赖 |
|---|---|---|---|---|---|---|
| A-15 | #1 `exp_name` / 输出目录（CDP L17） | 待核（用户原文未找到） | 候选：固定绝对目录 `P/runtime/train_autobot_v1/<seed>/`，不用 Hydra 自动目录（冻结规格第 131 行草稿） | 草稿候选（非裁定） | GPU 试跑前 | 账本预占与写域（CDP L17） |
| A-16 | #4 `debug`（CDP L20） | 待核 | GPU 运行须为 `False`（CDP L20 候选栏） | 无 | GPU 试跑前 | 与 #21 logger 相关（`debug=False` 启用 WandbLogger） |
| A-17 | #5 `devices` / `strategy`（CDP L21） | 待裁定 | 单卡 `auto`（S2B 冒烟做法）/ 上游 `ddp`（CDP L21；TPL L458） | 无 | GPU 试跑前 | 决定采样器与样本顺序（DT #23） |
| A-18 | #6 `load_num_workers`（CDP L22） | 待裁定 | 可沿用 0（CDP L22 阻塞栏） | 无 | 训练前（不阻塞试跑） | worker 种子 |
| A-19 | #7 `train_data_path`（CDP L23） | 待裁定 | 须指向登记的训练批 H5；试跑用哪些批另定 | 无 | GPU 试跑前 | 训练集冻结（C 节） |
| A-20 | #9 `cache_path`（CDP L25） | 待裁定 | 未找到 | 无 | GPU 试跑前 | H5 产物布局 |
| A-21 | #10 `max_data_num`（CDP L26） | 待裁定 | `null` = 全部（上游值） | 无 | GPU 试跑前 | 1357 第 23 行规则（CDP L26 转引） |
| A-22 | #11 `starting_frame`（CDP L27） | 待裁定 | 上游 0；读 H5 分支不使用 | 无 | 训练前（不阻塞试跑） | — |
| A-23 | #12 `use_cache`（CDP L28） | 待裁定 | 未找到（只说明分支行为） | 无 | GPU 试跑前 | #9、#5 |
| A-24 | #14 `learning_rate`（CDP L30） | 待核 | 候选：不随 batch 缩放（冻结规格第 45 行草稿） | 草稿候选 | 训练前（不阻塞试跑） | #15；batch 变则须登记偏离 |
| A-25 | #15 `train_batch_size`（CDP L31） | 待试跑；冻结值空 | 草稿规则「取能跑的最大 2 的幂」 | 草稿规则 | 试跑产出；正式 batch 属 T7（CL L27） | batch size 试跑另批（CDP L77） |
| A-26 | #16 `eval_batch_size`（CDP L32） | 待试跑 / 待裁定 | 未找到 | 无 | 训练前（不阻塞试跑） | A1 入口设计 |
| A-27 | #17 `load_data_workers`（CDP L33） | 待核 | 候选：走 worker patch（冻结规格第 46 行草稿） | 草稿候选 | 训练前（不阻塞试跑） | 只在预处理分支生效 |
| A-28 | #18 `remove_outliers` 写入方式（CDP L34） | 值为协议要求；写入方式待核 | — | — | GPU 试跑前 | TPL L272 已填 `false` |
| A-29 | #19 checkpoint 保存参数（CDP L35） | 「保存参数按绑定版本核：待核」 | — | — | 训练前（不阻塞试跑） | 服务器 Lightning 版本 |
| A-30 | #20 early stopping 其余写法（CDP L36） | 依赖验证指标的早停已有原文；其余写法待核 | 候选：不做 early stopping（冻结规格第 36 行草稿） | 草稿候选 | 训练前（不阻塞试跑） | — |
| A-31 | #21 logger / 外联（CDP L37） | 待核 | 候选：关闭 wandb 等外联（草稿；偏离登记 #4）；TPL L580：本实现只接受 `none` | 草稿候选 | GPU 试跑前 | — |
| A-32 | #22 Trainer `precision`（CDP L38） | 待核 | 未找到 | 无 | GPU 试跑前 | 服务器 Lightning 版本（T0） |
| A-33 | #23 `MultiStepLR(verbose=True)`（CDP L39） | 待核 | 适配方式属入口偏离 #10；TPL L640 本实现只接受 `none` | 无 | GPU 试跑前 | 服务器 torch 版本 |
| A-34 | #24 optimizer 缺省（CDP L40） | 上游默认（缺省值待核） | — | — | 训练前（不阻塞试跑） | torch 版本 |
| A-35 | #25 实际采样顺序与曝光（CDP L41；= DT #23：strategy、sampler、shuffle、set_epoch、drop_last、种子） | 「实际采样顺序：待核」（CDP L41）；DT L41「开放」 | 未找到 | 无 | GPU 试跑；训练批准（DT L41） | 「按绑定版本核；真实读取中闭合」（DT L41） |
| A-36 | #27 checkpoint 内容与恢复（CDP L43） | RNG 范围、恢复 hash 组成、cgroup 内存上限：待裁定；其余需实现证据 | 未找到 | 无 | GPU 外壳：GPU 试跑前；其余：训练前 | — |
| A-37 | #28 入口偏离登记 #1–#14（CDP L44） | 待裁定 / 待补 | 未找到（逐条内容在 `ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md`，本单未读） | 无 | GPU 试跑前 | 入口实现 |
| A-38 | 冻结规格 v0.68.1 §7 五项的用户签署（DT #7） | 「五项未签」（DT L23；CDP L77） | 五项内容：本单所读文件中未找到 | 无 | 训练批准（DT L23） | — |
| A-39 | 恢复理由预登记（TPL `preregistered_recovery_reasons`，L775） | 「内容未裁定」（TPL source） | 未找到 | 无 | F：正式训练前（TPL） | 1417 第 19 行（TPL 转引） |
| A-40 | 输出预算五项取值（TPL `budget_*`，L229、L790–L850） | 待裁定（「本任务不定值」） | 未找到；`budget_save_hard_limit_bytes` 不得取一次实测值当上界（TPL L805 source） | 无 | S：测试申请前；CL L27 第 4 项把预占上限列入测试申请 | 账本（CL 第 3 项） |

**A 节合计：40 项待定**（A-01–A-08 定义与总体 8 项；A-09–A-14 统计 6 项；A-15–A-40 配置 26 项）。

---

## B. 配置待定字段

TPL 共 59 个字段，其中 52 个 `value` = `__PENDING_DECISION__`（脚本解析；`notice` 中另有 1 处字面出现，不计）。stage_needed 含义（TPL `notice`）：L 本地实现；S 服务器测试申请前；F 正式训练前；S/F 测试写定、正式另定。「仅测试」= `required_in_modes` 只含 `segment` 或 `resume`。

| # | 字段（TPL 行） | stage | 来源（TPL `source` 摘要） | 正式训练前 / 仅测试 |
|---|---|---|---|---|
| 1 | `run_phase`（L13） | S | CL94 新增；由测试申请写定；formal 一律拒绝 | 测试申请前；正式另批 |
| 2 | `accumulate_grad_batches`（L58） | L | 1338 第 13–14 行：第一组短段取 1；值由测试申请写 | 测试申请（见 E-05） |
| 3 | `run_identity`（L73） | S | 测试申请逐运行写定 | 测试申请前 |
| 4 | `ledger_endpoint`（L88） | S | 账本地址，部署后写定 | 测试申请前 |
| 5 | `test_application`（L103） | S | 列清全部试跑预占申请文件，按 SHA 绑定 | 测试申请前 |
| 6 | `interpreter_path`（L118） | S | CL92 L5 观测值只是线索 | 测试申请前 |
| 7 | `site_pth_bindings`（L133） | S | 1338 第 11 行接受四个 .pth；SHA 由 T0 核定 | 测试申请前 |
| 8 | `entry_code_sha256`（L148） | S | 部署后写定 | 测试申请前 |
| 9 | `bound_import_sha256`（L163） | S | 13:20 第 1 点；T0 读取后写定 | 测试申请前 |
| 10 | `frozen_root_record`（L178） | S/F | 23:14 第 5 点；本地无真实记录 | 测试写定、正式另定 |
| 11 | `approved_verification_rule_version`（L193） | S | 23:36；由批准写定 | 仅测试（resume） |
| 12 | `parent_roots`（L205） | S | 23:20 第 3 点；恢复申请写定 | 仅测试（resume） |
| 13 | `verification_roots`（L217） | S | 23:36 | 仅测试（resume） |
| 14 | `budget_verification_reserve_bytes`（L229） | S | 四项子预留第四项；不定值 | 测试申请前 |
| 15 | `formal_stage_cap_bytes`（L244） | F | 1338 第 9 行：试跑取得实际体积后再定 | 仅正式（formal-only；属 CL 第 7 项预算） |
| 16 | `seed`（L338） | S/F | 三个锁定种子之一，运行前由批准写定 | 测试写定、正式另定 |
| 17 | `first_seed_lineage_sha256`（L353） | F | 种子非 20261006 时必填 | 正式前（首训种子填 null） |
| 18 | `exp_name`（L368） | S | CDP #1 | 测试申请前 |
| 19 | `output_dir`（L383） | S | CDP #1 | 测试申请前 |
| 20 | `write_domain`（L398） | S | CDP #1 | 测试申请前 |
| 21 | `debug`（L413） | S | CDP #4 | 测试申请前 |
| 22 | `accelerator`（L428） | S | CDP #4 | 测试申请前 |
| 23 | `devices`（L443） | S | CDP #5 | 测试申请前 |
| 24 | `strategy`（L458） | S | CDP #5（单卡 auto 还是上游 ddp） | 测试申请前 |
| 25 | `train_shuffle`（L474） | S | CDP #5、#25 | 测试申请前 |
| 26 | `drop_last`（L489） | S | CDP #25；上游 False | 测试申请前 |
| 27 | `use_cache`（L504） | S | CDP #12 | 测试申请前 |
| 28 | `cache_path`（L519） | S | CDP #9 | 测试申请前 |
| 29 | `train_roots`（L534） | S/F | CDP #7、#10、#11；\|H\| 来自未冻结的冻结记录 | 测试写定、正式另定 |
| 30 | `frozen_h_manifest`（L550） | S/F | 训练集冻结记录（未冻结） | 测试写定、正式另定 |
| 31 | `load_num_workers`（L565） | S | CDP #6 | 测试申请前 |
| 32 | `logger`（L580） | S | CDP #21；本实现只接受 none | 测试申请前 |
| 33 | `profiler`（L595） | S | 入口偏离 #8（上游 simple） | 测试申请前 |
| 34 | `precision`（L610） | S | CDP #22 | 测试申请前 |
| 35 | `float32_matmul_precision`（L625） | S | CDP #22；偏离 #9（上游 medium） | 测试申请前 |
| 36 | `multistep_lr_adapter`（L640） | S | CDP #23；本实现只接受 none | 测试申请前 |
| 37 | `lr_scale_with_batch`（L655） | S | CDP #14 | 测试申请前 |
| 38 | `learning_rate`（L670） | S/F | CDP #14（上游 0.00075） | 测试写定、正式另定 |
| 39 | `train_batch_size`（L685） | S/F | CDP #15（试跑产出） | 测试写定、正式另定 |
| 40 | `required_process_env`（L700） | S | 1403 第 9 行；按服务器 torch / CUDA 文档核定 | 测试申请前 |
| 41 | `upstream_config_yaml`（L715） | S | 服务器路径未读 | 测试申请前 |
| 42 | `method_yaml`（L730） | S | 服务器路径未读 | 测试申请前 |
| 43 | `unitraj_root`（L745） | S | 服务器环境只读读取 | 测试申请前 |
| 44 | `bound_source_sha256`（L760） | S | 只有 base_dataset 已绑定（c190bd89…） | 测试申请前 |
| 45 | `preregistered_recovery_reasons`（L775） | F | 1417 第 19 行；内容未裁定 | 正式前 |
| 46 | `budget_reservation_bytes`（L790） | S | 输出预算 | 测试申请前 |
| 47 | `budget_save_hard_limit_bytes`（L805） | S | 单次保存硬限；不得取一次实测值当上界 | 测试申请前 |
| 48 | `budget_log_reserve_bytes`（L820） | S | 日志预留 | 测试申请前 |
| 49 | `budget_recovery_copy_reserve_bytes`（L835） | S | last / 恢复副本预留 | 测试申请前 |
| 50 | `budget_failure_retention_reserve_bytes`（L850） | S | 失败留存预留 | 测试申请前 |
| 51 | `segment`（L865） | S | 固定短段 epoch 数与样本集合 | 仅测试（segment） |
| 52 | `coverage_declared`（L877） | S | 1409 第 21 行；验收段覆盖项 | 仅测试（segment） |

统计：S 42、S/F 6、F 3、L 1（另 L 类已填值字段 7 个，见 D 节）。仅测试 5 个（#11–13、#51–52），仅正式 1 个（#15）。

**CDP 中有、TPL 中没有对应待定字段的项**

| CDP 键（行） | 状态（CDP） | 阻塞 GPU 试跑 |
|---|---|---|
| #8 验证循环实现（L24） | 方向已裁定；实现待实现 | 是 |
| #16 `eval_batch_size`（L32） | 待试跑 / 待裁定 | 否 |
| #17 `load_data_workers`（L33） | 待核 | 否 |
| #19 checkpoint 保存参数（L35） | 待核（TPL 只有 `checkpoint_monitor`=null） | 否 |
| #20 early stopping 其余写法（L36） | 待核 | 否 |
| #24 optimizer 缺省（L40） | 缺省值待核 | 否 |
| #26 无验证方案自身重复性等（L42） | 待实测（A1 证据，见 C 节门 3） | 否 |
| #27 RNG 范围、恢复 hash、cgroup 上限（L43） | 待裁定 / 需实现证据 | GPU 外壳：是 |
| #28 入口偏离 #1–#14（L44） | 待裁定 / 待补（TPL 只覆盖 #8 profiler、#9 float32） | 是 |
| #29 参照与评分器（L45） | 三层都未完成（定义层见 A-08） | 否 |
| §2 最终解析值（L47–57） | 入口实现后才能得到 | — |

---

## C. 四道门及冻结记录的签字条件

总条件：协议第 290 行「任一未通过不得训练」（CDP L71 转引）；默认关闭须登记为「默认关闭及另审边界」，不能写成 STAT 已通过；冻结记录须分列（CL L29）。

**门 1（7a 计数与共同步长登记）**
- 关闭证据：「两记录 v2 审阅 → 签字；扫描另批」（DT L20）。两记录 = 勘误衔接记录与 7a 登记（DT L20；CDP L75）。
- 7A 批准项（全部未勾，7A L122–128）：C1 定义；C2 枚举单位与 S 取用规则，含第 8 批 S 来源（规定的核对未做）；C2.2 #21–#23 落实与契约第 15 行差异的处理；C3 派生方式；服务器扫描提示草稿（另批执行）。
- 前置事实缺口：服务器只读扫描 CL v0.78 未批；第 2–5、1 批 expected_set 与 C3 派生计数未汇总（DT L20）；第 9–20 批 S「未找到」，第 2–5、1 批「待 C-2 回执」（7A L57–58）；第 8 批 S 的核对未做（DT L39，阻塞「冻结」）。
- 待裁定：A-04 至 A-07（DT L38；7A L59、L70、L73、L97）。
- 勘误衔接记录（`ERRATA_BRIDGING_RECORD_v2_DRAFT.md`）：本单未读。

**门 2（候选历史信息审计 A1–A5）**
- 关闭证据：「记录 v2 审阅 → 签字」（DT L21）。
- CHA 批准项（全部未勾，CHA L162–166）：A1–A4 按 v0.68.1 原文登记；A5 按 §1 登记（默认协议总体 + 覆盖问题 + 实现路径待定；D1 全帧判据为规范；B1 只作选定方向）；附件 A 作为事实附件登记。
- 训练前另须批准 A5 甲层方案（A-01；R1020 L16；CDP L76）。
- 未定项：A-02、A-03（CHA L131、L158）。

**门 3（训练配置）**
- 关闭证据：「待裁定项由用户逐项定；最终解析值在入口实现后核对」（DT L23）。
- 依赖全集（CDP L77）：v0.68.1 §7 五项签署（A-38）；CDP §1 全部待核 / 待裁定 / 待试跑项（A-15–A-37）；运行入口实现与偏离登记；最终解析值核对；checkpoint 与恢复规则及实现证据；参照与评分器定义层（A-08）；A1 成立证据；batch size 试跑（另批）；CONFIG_LOCK_AUDIT（未生成，DT L23）。
- A1 成立证据关闭条件：「无验证训练方案自身的重复性测试 + 无 dev 依赖证据 + 事后评估口径证据」；现状「待服务器测试」（DT L31）。
- TPL 52 个待定字段（B 节）。

**门 4（STAT-INFERENCE）**
- 关闭证据：「STAT 记录 v3 分层登记（已出）→ 签字」（DT L24）。
- SGR 批准项（全部未勾，SGR L150–155）：D1（实现与单元检查；20 格、5 类 DGP 按 G1 / V1 登记；中断与复用沿革；元数据依赖审计）；D2 时点为训练后、确认前；D3 失败规则；依赖问题按两层保留为未决项。
- 未完成且约束训练批准（SGR L185–187）：D1–D3 分段解释的批准与签字；20 格结果的登记审阅；针对已有元数据依赖风险的统计决策与登记（方法未批准，未关闭）。
- DT #9 关闭证据：统计决策草稿写清四项 → 用户批准与登记（DT L25）；对应 A-09–A-14。R1552 L29：「正式推断默认关闭」也须写入有效记录。
- 不属训练前：D2 诊断在训练后、7b 放行及 confirmation 开放前完成（R1020 L11；SGR L189）。

**训练集冻结记录**
- 关闭证据：「用户签署；各自另批」；现状「未做」（DT L44）。
- 须分列「训练数据冻结」与「dev 评估产物待闭合」，不能把整个 train/dev 包写成已冻结（R1020 L20；DT L44）；TSF L304：该分列「本次未做」。
- TSF 内无勾选式批准项区：未找到。
- 内容缺口：第 0001–0005 批各栏「待 C-2 回执」（TSF L11、L15–19）；第 9–20 批 `0.h5` / provenance SHA「未找到」（TSF L23–34）；B7 写前峰值「未找到」（TSF L244；DT L44）。完整判据见 CL L24（第 1 项）。
- CDP L80 门外同属训练前项：训练输出目录进入空间账本；GPU 外壳 V 测试；训练放行另批。

---

## D. 已裁定、无需再批（本单依赖的部分）

| 事项 | 裁定内容 | 出处 |
|---|---|---|
| 首训基线 | v1 清单为当前基线；T7、T8 另批但属首训前置；第 9–20 批回执并入 G3b 点名读取 | R1552 L8、L12–15、L30–31；CL L4 |
| 影响首训的决定不后置 | 训练配置、A5 / 参照定义、统计风险登记训练前完成；「正式推断默认关闭」须写入有效记录 | R1552 L29 |
| 论文组织路线 | 选甲；headroom 排序预测效度为次要分析；θ1–θ4 不能写成「已冻结」 | R1552 L12、L16–21、L25–27 |
| C-05 | D2 完成时点原文已核；20/20；G1 / V1 复用不重跑；不等于整份 STAT 批准 | R0948 L50–51 |
| C-06 | 删除「同种子开 / 关验证轨迹等价实测」；改为无验证方案自身重复性、无 dev 依赖、事后评估口径 | R0948 L53–54；DT L31 |
| C-07 | #17：触发锚点无效作数据 / 映射异常停下；#18：H5 须覆盖整个 R，不取 R∩H，T 的覆盖与 T∖R 另报 | R0948 L56–61 |
| C-10 | 训练前须完成统计决策与登记；0.512 不是训练否决阈值，也不被 G1 / V1 抵消 | R0948 L63–66 |
| C-11 | D2 在训练后、7b 放行及 confirmation 开放前完成；训练前统计决策不随之后移 | R1020 L10–12 |
| C-12 | 训练前须批准 A5 甲层方案；B1 补写、独立确认、dev-v1 残留验收在条件满足后不单独阻塞训练启动，但须在正式评分等之前闭合 | R1020 L13–20 |
| C-14 | 评分 / 参照三层：定义层阻塞训练批准；实现层阻塞正式评估；结果层阻塞 headroom 研究；#20 拆开 | R1020 L21–27 |
| 后置边界 | dev 补写、dev-v1 残留验收、评分实现按既定后置边界，不提前 | CL L28（DT 行 6 乙层、16 实现层、17a） |
| C-15（第 17 行拆分） | 17a / 17b / 17c 拆开，不整行关闭 | DT L5；CHA L256–262；TSF L294–302 |
| STAT：敏感性定位 | 2A / 2B 仅作敏感性候选；2E 是「留一影响度范围」，不是置信区间；敏感性一致不能开门 | R1039s L25、L34–37、L43 |
| STAT：诊断只关门 | 3A、3B、不可计算只负责降级 / 阻断 / 另审；全部未触发最多写「未发现这些诊断定义的不稳定」 | R1039s L42；SO3 L13、L53 |
| STAT：冻结时点 | 采用 4A；3D 触发后门保持关闭并另审；4B 不采用 | R1039s L45；SO3 L81 |
| STAT：DGP | 只换推断方法可沿用同一 DGP、另立验证版本 | R1039s L46；SO3 L72 |
| STAT：统一 family 触发 | 8 个设计效应取 DE_max；全部逐项报告；缺位记未知，不缩小分母 | R1047 L23–25；SO3 L46–47 |
| STAT：三处修订 | 3B 只在 development 执行；开门路线、方法规格与验证计划训练前冻结，未选定则登记默认关闭；数值 c 须在 D2 前完成校准与独立验证 | R1047 L26–30 |
| STAT：3B 对齐 | 任一参数触发 3B，完整四参数门保持关闭，不组较小 family | R1057 L29；SO3 L52 |
| CDP #2 恢复路径 | 恢复时显式传入路径；原文已核 | CDP L18 |
| CDP #3 种子 | 三个锁定种子为协议要求；20261006 先行 | CDP L19；TPL `seed_policy` L317 |
| CDP #8 A1 方向 | 训练不依赖 dev、不跑逐 epoch dev 验证（实现方向） | CDP L24 |
| CDP #13 `max_epochs` | 固定 epoch；取值规则原文已核（入口解析待核） | CDP L29；TPL L256（=100）。另见 E-06 |
| CDP #18 `remove_outliers` | 协议要求明写 `False` | CDP L34；TPL L272 |
| CDP #19 checkpoint | 主检查点 = 最后 epoch；dev 最优只作密封补充；每个完成的 epoch 保存、不按 dev 淘汰、`monitor=None` | CDP L35；TPL L302 |
| CDP #20 早停 | 依赖验证指标的早停：原文已核 | CDP L36 |
| CDP #25「不重排」所指 | 指 agent / 槽位及 S0 输入基线 | CDP L41 |
| TPL 已填值字段（L 类） | `stage_name`=autobot_training；`stage_test_cap_bytes`=16 GiB（只用于测试）；`max_epochs`=100；`remove_outliers`=false；`num_sanity_val_steps`=0；`checkpoint_monitor`=null；`seed_policy` | TPL L28、L43、L256、L272、L287、L302、L317 |

---

## E. 源文件间的矛盾或不一致（只列，不解决）

- **E-01 模板字段数。** DT L23：「RUN_CONFIG_TEMPLATE 42 字段中 37 待定」；CL L28：「模板 42 字段中 37 个待定」；CDP L393：「`RUN_CONFIG_TEMPLATE.json` 的 37 个待定字段未填值」。↔ TPL（`RUN_CONFIG_TEMPLATE_v2.json`）：59 个字段，52 个 `__PENDING_DECISION__`（脚本计数）。前三处指的是旧模板 `RUN_CONFIG_TEMPLATE.json`，CL 第 5 项引用的仍是旧数。
- **E-02 B1 与训练是否并行。** CDP L8：「**B1 实施与正式训练是否并行：待裁定**」；CHA L82：「B1 实施能否与正式训练并行：**待裁定**」。↔ R1020 L17：「B1 实际补写、独立过滤确认和 dev-v1 残留验收可以尚未完成，不单独阻塞训练启动」。CHA L264 自注「第 82、198 行（B1 并行，C-12）不属本次范围」，没有加替代注记。
- **E-03 冻结记录分列。** R1020 L20 / DT L44 要求冻结记录分列「训练数据冻结」与「dev 评估产物待闭合」。↔ TSF L304：「分列（1020 第 20 行）本次未做」；TSF L138–139 仍把 A5、dev-v1 残留验收写在 B4 同一表内。
- **E-04 STAT 路线是否「已定」。** R1552 L21：「正式推断是否开放，仍受已定 STAT 路线约束」；R1552 L29：「"正式推断默认关闭"也须写入有效记录」（无「如采用」）。↔ SO3 L59：「正式推断的开门依据（[待裁定]，单列）」；R1057 L30：「方法、阈值、验证运行和训练仍未批准」；CL L28：「「正式推断默认关闭」（如采用）必须写入有效记录」。
- **E-05 `accumulate_grad_batches` 的 stage。** TPL L58 起：`stage_needed` = 「L」（`notice`：L = 本地实现），值却是 `__PENDING_DECISION__`，`source` 写「值由测试申请写」（对应 S 的定义）。
- **E-06 `max_epochs` = 100 的依据。** CDP L29 候选栏：「取上游值 100 的裁定原文未找到」；状态栏引 1859 第 44 行：「100 是报告抄录到的上游值，最终入口解析仍需核实」。↔ TPL L256 起：值 100，stage L，`source`「RULINGS_2026-10-28_1859.md 第 44 行（固定 100 epoch；上游抄录值，入口解析仍须核）」。
- **E-07 A5 批准项与 C-12 要求的范围。** CHA L163 批准项：「A5 按本记录 §1 登记：默认协议总体 + 覆盖问题 + 实现路径待定」。↔ R1020 L16：训练前须批准「A5 的总体、覆盖规则和缺口处置方案」，并登记 783 个缺口、dev-v1 未验收状态及后续验收条件。CHA 批准项没有缺口处置方案一项。
- **E-08 文件标题版本与文件名不符。** CHA L1 标题「候选历史信息审计记录 v2」，文件名为 v5；TSF L1 标题「训练集冻结记录 v1」，文件名为 v5。
- **E-09 CDP 内的旧路径指针。** CDP L65 指向 `freeze\TRAINING_SET_FREEZE_v1_DRAFT.md`，L75–78 指向 `records\..._v1_DRAFT.md`。↔ 现行草稿为 cl93 下的 v5 / v2 / v4 文件（DT L5）。
