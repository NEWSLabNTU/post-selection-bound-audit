# 执行任务 CL v0.81：阶段 C 收尾后的本地准备（只本地；不连服务器、不用 GPU、不改任何已提交产物与已部署文件）

状态：DRAFT_FOR_REVIEW，修订 r2（10/29 09:52 按用户意见补四处：P1(f) 身份连接改为精确差集 + 三态标记 + T ⊆ 冻结锚点核对；P2 四闸明确为快照演练并保留全部原义务；P3 B-0 改在新目录生成、保留旧版；R14 加 UNVERIFIED 规则与重复警告对反例）。依据：`cl75_driver_v4\SERIAL_RUN_REPORT_v4.md`（f283ea1c…）、`cl75_driver_v4\HANDOFF.json`（9c20b9ec…）、`cl75_driver_v4\stage_c\evidence\`（dev-v1 回执 49df3b1b…、progress 副本）、cl75_driver_v4 代码集（PAYLOAD_MANIFEST 2afe0f9f…）、修订 v0.74（b1022060…，不改）、`cl76_supplement_6_7\PROMPT_CL_v0_76_2_supplement_batches_6_7.md`（c045bb80…）与 `STAGE_A_REPORT.md`（3977a22a…）、用户 10/29 09:41 裁定。

**总规则**：全部在本地；不连服务器（阶段 C 轮询已结束，本任务没有任何 SSH）；不运行 GPU 作业；不改 `cl75_driver_v4\` 已部署文件、`stage_b*`、服务器上任何文件；新工作放新目录；所有未决项标「待裁定」，生成文件状态 DRAFT_NOT_FROZEN；每个数值附来源文件、SHA、行号；找不到的写「未找到」，不推断；需要服务器只读读取才能闭合的项，写明所需命令、路径与要记录的哈希，标「需另批只读读取」。任一包受阻不影响其他包，写明原因。不得为通过测试放宽 v0.74 或 dev 判定的任何定义。

## P1. dev-v1：诊断正式化、14 项窄规则 R14 与反例测试、确认外壳入口审查、T/R 身份连接（`cl81_dev_v1\`）
- **(a) 调用链绑定**：用生产补丁版 `base_dataset.py`（c190bd89…；由 vendored 上游 LF 版 dbb15c61… + worker patch 2464fb2d… 重新派生并 diff，确认差异只在第 65–67 行）给出确切行号：`get_interested_agents` 无有效中心候选时的 `no center objects` 打印与 `return None, []`；`process` 的 `if center_objects is None: return None`；`process_data_chunk` 的 `try/except` 打印 `Warning: {} in {}`；`postprocess(None)` → `get_kalman_difficulty(None)` 抛出的 TypeError 文本。本地测试：对 `postprocess(None)` 捕获异常文本，须恰为 `'NoneType' object is not iterable`；用桩数据触发 `get_interested_agents` 空候选路径，记录两行打印的先后顺序。结论措辞只到「该调用链在绑定源码上成立」，不写「因此这 14 个事件不是转换器故障」。
- **(b) 完整日志核查的准备**：14 个场景的核查需要 dev-v1 完整 `native.log`（若本地 `stage_c\evidence\receipt_reads\` 无全文，则标「需另批只读读取」并写出只读命令：按 scene_id 与 export_name `sd_nuplan_v1.1_<scene_id>.pkl` 全文检索所有相关行、记录行号与日志 SHA、同一 worker 流中两行之间是否夹有其他 export_name 的行）。先从本地证据（写入器适配层与 native.log 生成代码、已有日志片段）查明 native.log 的行是否带 worker / 调用上下文标识；若原始日志没有足够信息确定上下文，相关项标 UNVERIFIED、保持阻断，不得以「两行身份吻合且相邻」推定上下文成立。产物零记录以回执逐场景计数为准，并写明如何从 H5 索引复核（本地不读真实 H5）。
- **(c) R14 窄规则（草案，待裁定）**：某缺失 ego 锚点的类别可由 EXCEPTION_IN_NATIVE_LOG 映射为 NO_CENTER_OBJECTS，当且仅当：(i) 同一 scene_id 与同一 export_name 在同一 worker 处理上下文中恰有一行 `Warning: no center objects at time step <t>, scene_id=<scene_id>`（t 等于锚点索引）和恰有一行 `Warning: 'NoneType' object is not iterable in <export_name>`，后者在前者之后，两行之间没有其他 export_name 的行；(ii) 全文中没有其他引用该 scene_id 或 export_name 的警告、异常或 traceback 行；(iii) 产物中该场景记录为 0；(iv) 映射记录保留原类别、原日志行（含行号与日志 SHA）、规则号 R14 与裁定依据。(v) 任一条件无法用现有证据判定（尤其 worker / 调用上下文）→ 结果为 UNVERIFIED，保持阻断，不以邻接补证。映射只解除「禁止启动过滤确认外壳」的阻断，不等于允许缺失。
- **(d) R14 测试**：正例一个；反例须全部不映射——异常文本不同的 NoneType、export_name 与 scene_id 不匹配、缺少两行之一、该场景另有额外异常或 traceback 行、两行来自不同 worker 上下文、两行之间夹有其他 export_name 的行、t ≠ 锚点索引、该场景记录 ≥ 1、同一场景重复出现该警告对（两对或多对；确保实现检查的是「恰有一行」而不是「找到一对」）、日志缺少上下文信息（须得 UNVERIFIED 而非映射）。
- **(e) 确认外壳与 dev 验收入口审查**（只读代码审查 + 本地测试，不部署）：在 `serial_driver.py` 等代码集中定位 dev 判定的过滤确认外壳：输入、输出字段、运行方式；是否能脱离驱动按裁定输入单独运行（类比 B-3 的 accept_residual），若不能，写明需要新增什么（工具、配置、账本语义）并只做本地草案与测试；若涉及新增账本语义，只列方案与影响，不在本地草案中默认采用。确认外壳的输出须**分别**记录：冻结 trajectory_filter 对该 ego 的判定与原因码；该 ego 在锚点步的有效性与对象类型条件；两者可同时成立，不设计为二选一。全部 783 项逐项确认，不只 14 项，769 项不默认已确认；未被确认为冻结 filter 丢弃者仍阻断。
- **(f) T/R 身份连接**（与过滤确认相互独立：确认回答「缺失是否符合转换规则」，身份连接回答「评估对象是否缺失」）：用已登记的 dev 评分资格名单（`eligibility_v1_0_1` 对 dev 的输出；找不到写「未找到」）与预登记的历史可用性规则，对 783 个缺失锚点逐项连接。T、R、H 身份信息齐全时直接给出精确差集名单与计数（T∖H、R∖H），不称上界；历史信息不足、无法判断 R 时逐项标「属于 / 不属于 / 未知」，分别给出确定缺口数、可能缺口上界与未知项数，未知不得填成不属于。另须核对 T 是否全部落在这 2,915 个冻结 dev 锚点内：未证明时，783 项连接只能报告「本次 dev 锚点范围内」的缺口，不得写成完整 T/R 覆盖报告。保留逐项表；不写「多为静止」之类未经数据证实的描述；ego 移动距离若需真实轨迹，标「需另批只读读取」。
- **(g) HANDOFF 绑定**：`HANDOFF.json` 中 dev 批次项 `tree_state` 为 null，实际残留树 SHA 在 `stop.close_held.residual.tree_state_sha256`（c9257f7b…）；本任务所有读取 HANDOFF 的工具须取后者，并加一例测试：把 null 当作「无需绑定」即失败。

## P2. C-2 续跑配置与本地测试（`cl81_c2_resume\`）
- 从 `serial_config_v4.json`（0fb017ff…）派生 C-2 配置：计划只含 2 → 3 → 4 → 5 → 1，顺序固定；不含 dev，也不含任何把 dev 视为 PASS 或跳过的语义；dev-v1 残留继续计费；旧 HELD 973eb53b… 保留不动。给出新配置 SHA 与逐键对照（旧 → 新）。
- 在 `serial_driver.py` 中核：起点/终点/顺序由哪些键决定；第 2–5、1 批的账本历史条目与输出根冲突（尤其第 1 批的 sample-gate HELD 输出根 `train-s02-batch-0001-autobot-sample-gate` 与全量产物根是否不同）只按本地已有证据登记，注明来源与时刻；源码只能证明配置如何使用账本，不能证明服务器当前状态；缺证据的写「待服务器预检」。
- **本地四闸演练是快照演练**：439,482,978,304 / 1,100,000,000,000 / 1,073,741,824 / 4,294,967,296 等数是 09:07:41 的账本快照，不是启动时的实时状态。四闸沿用原公式与全部义务（含隔离账本的计入方式、未来批次预占、实时 free 等），不得用这四个数替代。缺少真实输入时可用明确标注的测试夹具验证分支；输出只能写「快照演练 / 夹具测试通过」，不得写「服务器四闸已通过」。用现有本地演练工具（`stage_c\rehearse_stage_c_wsl.py`、`test_decide_c.py`）做干跑与判定测试；输出 `C2_LAUNCH_NOTES_DRAFT.md`，其中实时项留空标「待服务器预检」。不部署、不启动。

## P3. v0.76.2 的 B-0（新目录 `cl81_b0_supplement\`；原 `cl76_supplement_6_7\` 的工具、配置、16 文件暂存集与旧 SHA 一律保留不动）
- 在新目录生成 B-0 版本：从 v4 驱动 B-3 的 accept_residual 路径逐字搬回外壳前产物进程引用检查；加一例测试（一个进程持有产物文件句柄 → 拒绝启动 SUPP_EXPECT，独立退出码）；重跑现有本地测试集；生成新的 `supplement_committed.py`、配置（`code_sha256` 重算）、16 文件暂存集与 PAYLOAD 清单；交付旧 → 新的逐文件 SHA 映射。部署时由用户另批选择版本；不部署。

## P4. dev 专用 ego 补充产物的可行性审查（只读，`cl81_dev_v1\SUPPLEMENT_WRITER_FEASIBILITY_DRAFT.md`）
- 针对 A5 候选 (ii′)：生产写入器（writer adapter + 补丁版 base_dataset）能否在冻结 filter 丢弃 ego 的锚点上只产出 ego 记录而不改其他记录；定位 `tracks_to_predict` 的构造处（冻结 filter，第 993–1033 行）与一个「ego 豁免」会触及的全部代码点；输出身份（锚点、track id、slot 0 中心）与评分器 H5 映射是否兼容；需要的新产物根、账本任务、合同与审批。只给评估，不改生产代码，不实现。

## 交付
`cl81_local_prep\CL81_REPORT.md`：各包文件清单与 SHA、本地测试结果（含 R14 全部反例）、新 SHA 对照（C-2 配置、B-0 工具与配置）、未决项逐条「待裁定」、「需另批只读读取」清单、停止点。交付后停；服务器部署、续跑、dev 确认与残留验收各自另批。
