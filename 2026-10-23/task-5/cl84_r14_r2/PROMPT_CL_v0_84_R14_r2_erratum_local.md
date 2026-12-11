# 执行任务 CL v0.84：R14-r2（窄扩展）与阶段 C 报告勘误、14 项映射记录重生成、评分帧断言登记（只本地；不连服务器、不改冻结函数、不作放行）

状态：DRAFT_FOR_REVIEW。依据：`cl82_dev_v1_evidence\CL82_REPORT.md`（3d4675ab…，以执行方实算全 SHA 登记）及其 R1/R2 输出；`cl81_dev_v1\tools\r14_rule.py`（48b7227e…）与 `DEV_V1_P1_DRAFT.md`；用户 10/29 13:57 裁定。全部在本地，不需要 SSH；所有新文件状态 DRAFT_NOT_FROZEN；不改 `cl81_dev_v1\` 已交付文件，新版本放新文件。

## P1. R14-r2（新版本，不覆盖 R14 与其旧判定）
- 新文件 `cl84_r14_r2\r14_rule_r2.py` 与条文 `R14_R2.md`。在 R14 全部条件不变的基础上，仅新增一类允许行：同一绑定场景、同一已建立处理上下文、出现在 no-center 行之前、精确匹配绑定源码（`get_interested_agents` 正常分支）输出的 `Warning: object type in data is not a selected type for scene_id=<scene_id>`，且该行对应对象的类型值确实不在当次配置的选择类型集合内（从绑定配置核出集合并写明来源）；逐行保留原文、行号与计数。
- 其余条件不变：恰一对 no-center → NoneType、时间步匹配、场景零记录；其他异常、`obj_idx … not valid`、跨场景混入、重复警告对、顺序异常仍阻断。不得把「包含 not selected」当通用忽略规则，不得按 11 个 scene_id 硬编码放行。
- 上下文证据：本次采用「绑定的单次 `process_data_chunk(0)`、串行遍历与日志汇集代码 + 全文顺序证据（进度严格递增、场景不交错）」的组合；日志无 worker 标识的事实保留，不把进度单调本身写成单 worker 证明。
- 测试（新增，原 28 例须仍通过）：正例——零条、一条、多条合法 `not selected` 行；反例——类型仍属被选集合、提示出现在 no-center 之后、混入其他警告或 `obj_idx … not valid`、跨场景的 `not selected` 行。
- 用已取得的 `R1_NATIVE_LOG_EVIDENCE.json`（不再读服务器）对 14 项逐项重生成映射记录 `R14_R2_MAPPING_14.json`：每项给出 MAPPED / NOT_MAPPED / UNVERIFIED 与逐条件结果。这是规则修订的应用结果，不是 FILTER_CONFIRMED，不是缺失接受。

## P2. 阶段 C 报告勘误（原件保留）
- 新文件 `cl75_driver_v4\ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`（只新增，不改原件）。正文按用户裁定：「769 个 FILTER_SILENT 场景均未命中驱动用于该分类的两种异常模式（`serial_driver.py` 第 467–468 行）；其中 699 个场景在全文日志中有 `object type … not selected` 行，共 14,689 行。原文第 73 行『没有该场景的警告』表述过宽。FILTER_SILENT 是相对于该分类器检索模式的类别名，不表示日志完全无输出；历史类别名保留。」
- 绑定：原报告 f283ea1c…、native.log 与 R1 证据的完整 SHA（从 CL82 报告核出，执行方实算）、驱动版本（serial_driver.py 567968a6…）。

## P3. 评分帧全有效断言与资格判据差异登记
- 用已回传的 `R2_ELIGIBILITY_2915.csv` 的 `ego_valid_81`（来自 `state.valid`）在本地逐项核 `all(valid[21:51])`，与 `T_in` 对照，输出 `SCORING_FRAMES_ASSERTION_2915.json`（逐项 + 汇总 + 差异数）。审查方 13:5x 已用同一 CSV 核过一次：2,915/2,915 全部 `valid[21:51]` 全有效且 81/81 全有效，与 `T_in` 差异 0；执行方须独立重算并登记脚本 SHA，不引用审查方结果。
- 登记资格判据差异（不改冻结函数）：协议第 51 行要求 30 个 10 Hz 评分时刻有效；`eligibility_v1_0_1.py` 第 240 行只检查 `np.any(future_mask)`；两者一般不等价，本次因全部 81/81 有效而不改变 T、R 与 783 的结论；写入 `ELIGIBILITY_DISCREPANCY_REGISTER.md`，标「冻结评分规则前须消除，待裁定」，不得把该函数无条件称为协议 T 的通用实现。

## P4. CL82 报告两处描述修正（勘误附记，不改原件）
- 进程分类修改不写「更严」：写「纠正账本守护进程误分类，改用明确例外名单（只允许自身 shell 与账本守护）」，两规则非单向包含。
- Unpickler 修改按报告列出实际新增的内建类型（逐一列名），不写「补了 int」；注明不构成今后遇错即放宽名单的授权。

## 交付
`cl84_r14_r2\CL84_REPORT.md`：文件清单与 SHA、测试结果、14 项映射记录汇总（三态计数）、勘误与登记文件 SHA、未决项；交付后停。确认外壳的部署/运行、dev 残留验收、A5 均不在本任务内。
