# CL1225 | AutoBot 留出多对象签字单 · Q6 留存与扩模型规则 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-14 23:28 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**本机待签稿。** 继承 C17、C18 的全套约束，纳入负责人 2026 年 12 月 14 日 23:20（台北）对 Q6 和设计页第 57 行的裁定。以下两项已定，正式读取尚未签发。独立科学意见已收到，记录见 C20。保留原有分组和 Q6 方案，不采纳分段和替代。本文不修改原登记、原签字单或已验收版本 [C01][C02][C07][C17][C18][C19][C20][N01]。

## 1　次序、范围和科学决定

开发集 CL1016、WOMD CL1178 及其收货 CL1183 在先，留出随后。前两项已满足；WOMD 主读数未定。本次拟对 AutoBot nuPlan 留出集由 241 GPU0 辅助前向，三个系统共用第 2 条一次追加读取，同一父进程生命周期。目标为多对象分析及事后提出的单次换入分组，交付前须同步改定放行单、读取器声明和日志。主表 k=2、3、5 的 S_k − N6 原定义、阈值、判读和两条带不变。另列 S_k − S(F0)。保留 24 项登记重现核验，失败不出主结果。主表先固定，任何后续失败均不重读 [C01][C03][C04][C05][C06][C12][C13][C14][N01]。

**扩模型规则已定。** 设计页第 27–28、57 行原文不动。扩到其他模型的条件仍为主比较 S_k − N6 达到原阳性标准。未定只报数值，不扩。S_k − S(F0) 增量列作辅助证据，表注逐字写「看过 WOMD 与留出单对象结果后提出」。限描述，不能单独触发扩模型，不能否决主比较已触发的扩模型。CL1183 第 5 节提议不并入判据 [C04][C05][C19]。

## 2　Q6 限定留存

**负责人已签选 1。** 逐帧误差、原始标签和打分中间量不落盘，不经管道、日志外传，前向子进程隔离。例外为每窗每臂平均误差，在 241 受限新目录内存放一份 WINDOW_ERRORS_MAIN.npz。全动作 Top-1 保持关闭。目录按封存件管理。无键是数组不存窗口名，系统与臂仍标在数组名中，下标仍能通过 pop.keys 的固定次序回连窗口特征，不能称匿名。禁止导出映射或逐窗记录 [C06][C07][C10][C11][C12]。

拟把独立目录创建和文件独占创建分别预签、计次、外置记账，作为待审方案，不能把两项混作零次。任何打开都要负责人预签、计一次、入日志。目录 0700、文件 0600，原序列化字节在内存计算 SHA256，核写入长度和同步完成，回执明记未回读。不自动再开文件核摘要，隔离巡检、采证、备份和其他扫描。中断状态未知即保留并停报。正式措辞、计数和执行端绑定须经审签，不能凭本单开放 [C01][C06][C07][C10][C11][C12][N01]。

**留存期限已定。** 「论文录用后 30 天，或 2027-06-30，先到者销毁」。保留每窗每臂平均误差，不改为分段和。录用日期未定时按固定截止日管理，录用后取两者较早者。期限届满时，须由负责人亲口点名主机和确切路径后才执行销毁。未收到点名则停用、隔离保管，报负责人待处置。期限本身不授删除权，也不准提前自动删除。不得设置自动删除任务 [C07][C19][N01]。

留存与销毁记录栏　主机 241，实际独占目录及文件绝对路径 ______　写入字节 SHA256 ______　录用日期及凭据 ______　录用日加 30 天 ______　与 2027-06-30 取早所得期限 ______　负责人届时亲口点名的主机和路径及时间 ______　实际执行时间、执行人和销毁回执 ______。这里留空供将来如实填写，不预签删除 [C19][N01]。

## 3　事后提出的探索性分析

开发集既有总体结果后提出，已作开发探索，正式比较保持优先。沿用 C08 和 C09 的半径、切点和读法，评分前按完整原序列在受保护进程绑定分档。有效非自车车辆按锚点 20 平面距离 ≤30 米，合并上下文与候选、核完整身份、去重，0–4、5–9、≥10。零机会窗保留，不为缺失或稀疏格另切。仅在上述同一次读取内存中汇总 F0 总误差 E=S−N6，单位毫米，负值支持换对象，原主表收益方向 G=−E，带端点倒序取负。只输出各档和预设对比汇总，不落逐窗分组差 [C07][C08][C09][C10][C11][N01]。

报告各档机会率和原权重条件均值、三系统及均值，按录制、车辆日逐层等权。沿用留出原主带和披露门槛，补充日内再抽整段的配对带，三系统同抽。高减低、共同日对照、趋势与反转完全按 C08；逐格少于 30 窗或 5 日仅报覆盖，原限制更严则从之。只描述探索性关联，不影响主判读。未在真实入口实测，不据合成结果豁免终审 [C01][C07][C08][C10][C11][N01]。

## 4　放行前补齐

逐项核登记来源、历史对象接口、主带和分组原序列、旧 7b、三系统身份、配置和程序、逐机依赖与容量、独占日志及第 1 条闭合。旧 WALK 和 EVIDENCE 限旧版。根据最终差异重出两表，核合成回执及失败处置。科学征询与处置、独立终审、负责人签字及按摘要启动令分列。任何缺项均停，不能启动服务器或预约 [C01][C03][C07][C10][C15][C16][N01]。

已裁定栏　Q6 选 1 和留存期限已定。设计页第 57 行照旧，增量限描述，CL1183 第 5 节不作判据。以上均不代替正式上线签字 [C04][C05][C07][C19][N01]。

待签栏　扩展用途与探索性补充登记 ______　Q6 首次创建与后续打开的逐项签署和计次 ______　独立科学意见处置 ______　最终入口、WALK 与 EVIDENCE 摘要 ______　独立终审 ______　负责人、日期及确切授权摘要 ______。当前不得预约、启动、开读或删除 [C01][C07][C17][C19][C20][N01]。

```claims
C01 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C02 | sha | T5\cl1220_multiobj_readiness_and_deployment\CLAIMS_GATE_CL1220_READINESS.txt | 100727acaddb2bd3073a7edeb81823a34a45cf84c86b5a35f747d82e3fdbd461
C03 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C04 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C05 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C06 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md | 697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374
C07 | sha | T5\cl1220_multiobj_readiness_and_deployment\OWNER_CL1220.txt | 0ef405107ce45f07f12941865b46d2c3fe1efb8350fd8d1b378154f2ac545289
C08 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C09 | sha | T5\cl1218_autobot_dev_scene_groups\REPORT_CL1218_DEV.md | f3124cdd9a105b9920cb3c405f8ed172debf42e46293e848eb16b6be07ad7f08
C10 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\paired_r2\REPORT_CL1220_PAIRED.md | cc0f2c0ca35ee34227fe7fc5ff34eb1ce53aeeee93e581298e51716e201040e9
C11 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\paired_r2\offline1220.py | 40c08738a5d5022f3f95aca8a00bf44573d41e4d49ac87022dfa58611f32ad1a
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_label.py | 73aee7e4b1a421a1a21fbfb54881e3a3ad3f57a2bce8e80c823e5ad7fbbebeb1
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\make_release.py | fd7ad97c1b71c82d41fde225a765b9ca1e97e603c25bc794fd7e4d99516ca85f
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\launch\ho_access_log.py | 3d70a151270ed7031670d45c8c094c9d06b8b4d68839340826ab5df83b3fa57d
C15 | sha | T5\cl1208_multiobj_heldout_prelaunch\WALK_CL1208_HO_MULTI_20261214_r2.md | b1d084a3f0966d3c984bd3f9a8acbfe147c631a194b5a6b5055595196f8f270e
C16 | sha | T5\cl1208_multiobj_heldout_prelaunch\EVIDENCE_CL1208_HO_MULTI_20261214_r2.md | ab5511f567f65f1f8ed3903f4065392c3ddba6d1fa751ad1eca6a7fd9cc61343
C17 | sha | T5\cl1220_multiobj_readiness_and_deployment\DRAFT_CL1220_CL1208_REVISED.md | 266b23d2737fcc2af1590c689abb436d677646435786460e3a81395fad076b53
C18 | sha | T5\cl1220_multiobj_readiness_and_deployment\CLAIMS_DRAFT_CL1220_CL1208_REVISED.txt | f77e9e4efa4020530d20c862f86989676d6b5ca0bb222a40416257e9d51b7fad
C19 | sha | T5\cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt | b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C20 | sha | T5\cl1221_scientific_consultations\REVIEW_CL1221_FINAL.md | cd17ffaee6ffa9cb7780bea06b6bf5fb65e5e767f0c7fc2d58aeb58cbc93dbca
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
