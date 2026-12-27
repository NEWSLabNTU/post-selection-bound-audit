# CL1217 | CL1207 r5 一次排程暂停补充签字页 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none
Kind: ruling

科研（9） · 2026-12-14 22:12 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**待签，无部署权。** 与 C02 原件合读，保留原字节。本页以负责人最新要求补足第 5 节，确定第 3 节的事后门槛 [C01][C02][C03][N01]。

## 决定与作废

已核原文。r5 写的是「决定在 07 任何验证或测试结果前做出，与结果无关」，已定登记外偏离，亦写「若前向先就绪且 07 未初启，本次例外作废」。本次按负责人要求明确扩大到训练结果，所有未先起跑的情形均作废。依据决策时在等卡的记录与原裁定，决定在先，不根据损失或验证表现安排 [C01][C02][C04][C09][N01]。

**拟签条款**　142 GPU1 的 MTR nuPlan 20261007 为主线 Wayformer nuPlan 留出前向让卡，决定在出现任何 07 结果之前做出，包括训练、验证和测试。与结果无关。限 a0001 至 a0002 一次，台账和论文披露为「一次事先安排的排程暂停」，明列登记外偏离，不归作基础设施中断。若 07 未先起跑，签字作废，留“未使用”记录，不得转用 [C01][C02][C09][N01]。

Wayformer 自身 7b 第 13 项签署前不部署让卡程序。签后仍须满足原工程交接和前向放行条件。保留让卡请求、轮末检查点、独立副本核验、停续时刻、父链、首轮实测和损失记录。首步前精确核对恢复状态及采样，沿用 r5 的实际首批与后续计划之区分。任何不符或缺证均停报。训练登记没有要求全程逐位确定，续跑未经真卡逐位验证，不宣称以后轨迹等价 [C01][C02][C08][C09][N01]。

## 已定的损失粗筛

A 和 B 分别取暂停前末五个和恢复后首五个微批。S = median(|Aᵢ|)，取损失本身。S ≤ 1e−8、缺值、不齐或非有限均报无法判读。其余报告有符号的两比值，|B₁−A₅|/S > 1 或 |median(B)−median(A)|/S > ½ 提示 [C01][C06][C07]。等号不提示。不另加逐条限制 [C01][C02][C05][C06][C07]。

未校准，只抓明显异常。尾批与首批样本不同，可能误报或漏报。仅作事后报告，粗筛不影响训练、不决定停续或检查点，不等第五批。C07 是定值副本，未导入、编译、测试、运行或部署。保留原件 C05 [C01][C02][C05][C06][C07][N01]。

拟签　同意 CL1207 r5 与本补页合读，限上述一次事先安排的排程暂停。签字本身不批准部署 [C01][C02][N01]。

```claims
C01 | sha | T5\cl1216_wf_issuer_metadata\OWNER_SCOPES_1216_1218.txt | 167934cfa5516c8a5a842b1d748afb0460b8bd2563e73f8998346eec72bed927
C02 | sha | T5\cl1212_mtr07_exact_restore\GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.md | f70c9e8473f499f272a2601899f779d262b61efff5a940cad484e736a1f24160
C03 | sha | T5\cl1212_mtr07_exact_restore\CLAIMS_GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.txt | 69dd18671dfd7ac59b405e49b555386ca9a33f744b47811122bef41d3de41810
C04 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2878_10.2.15.142\stdout.txt | 2c1e47b215864674f2e34ea0c91f8f98ba2c805b0972dcce3e4fe1a056fe5405
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\loss_advisory.py | 94255b4e624e5a51f6cc7c7889491ba507e80ac8f625372b1b98223b487cd1cf
C06 | sha | T5\cl1212_mtr07_exact_restore\CODEX_LOSS_REVIEW_EXTRACT.txt | 451c3da6a0613586161b102ccb3a2c5ca6e973943734b2a822cb9ce0938c4f60
C07 | sha | T5\cl1217_mtr07_owner_screen\loss_advisory_owner.py | 092c46c036b99e6f3a5970dcbe972a6f1644a5a133d5736fede95b758011c783
C08 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C09 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
