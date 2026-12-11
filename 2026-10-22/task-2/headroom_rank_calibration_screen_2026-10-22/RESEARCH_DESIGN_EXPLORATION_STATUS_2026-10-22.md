# 研究设计探索状态（2026-10-22）

状态：`DRAFT_NOT_APPROVED`。本页只汇总候选设计探索，不修改冻结登记、不自动采用任何重抽方法，也不构成读取 confirmation、训练或执行后续统计的授权。排序关联条款仍是 concept draft，不能冒称五项研究设计问题已全部解决。

## 已完成的三项实际验证

### 1. Toy 反例与基础语义

文件：`headroom_ordinal_synthetic_candidate_2026-10-22/MINIMAL_SYNTHETIC_RESULTS_V0_1.json`，SHA256 `a4536cdefd88655afd1e216fd07dbb69238336c7454fa781a6818c7e0e8a7f03`；脚本 SHA256 `271aa960bd4a708c05ccdbe0aa9733a123e1ae6a9e40fcb5910526dd3ec48b98`。

midrank、constant→NA、窗口→recording→vehicle-day等权聚合均按候选定义通过。三个预写反例证明：原始 `U` 与 `D=U−R_swap` 回答不同问题，D不能替代U；策略族平均可掩盖成员伤害；legal zero swap必须进入有合法动作时的uniform PMF，不能混同结构no-op。结构no-op加入主总体后，示例 `rho(H,U)` 从合法-swap人口的`0.5`变为全总体的`0.8`，直接说明人口改变会改变estimand，不能把敏感性人口当作同一主结果。

### 2. Weighted-rank / pigeonhole 可实施性

文件：`headroom_pigeonhole_candidate_2026-10-22/PIGEONHOLE_FEASIBILITY_RESULTS_V0_1.json`，SHA256 `23f3106e08fb7d8b292eb9e37a2abd7ad6d73ac6c49ad818b5d917f798838669`；脚本 SHA256 `b8bd127316d4015869fd6d104eb1502a5c5c37af7c52c344142c2212954a3c58`。

整数权重下，重算weighted midrank Spearman与展开数组结果精确一致；六参数可共享同一组重抽权重；空权重、零方差和非法权重均显式记NA原因，不静默补抽。243行人工布局的100次小运行无退化、耗时约0.13秒，但每次乘积权重平均产生146.09个零权重行。结论仅是“可实现且支持可能很稀疏”，不是采用该方法或其真实有效性的证据。

### 3. 两DGP初步校准筛查

设计manifest SHA256 `508ff9d06310642185889eccc72c6434f85fb6c5aa775b0a89df0c6f9ca03622`；人工布局 SHA256 `420d72744af62bf5bcfdad7bd6d0b225dba4170646e9874363dbc942af57afc4`；结果 SHA256 `e6ca5834196575572a8cfaa85f40d1fc7e2b4fb2724365c4dd1d1868690edf3f`；脚本 SHA256 `bb4a341aa0554521541be8bf628bd4d8d8e2005c523514ec7b5b78474401814b`。

在所有总体Spearman真值由构造严格为0的50 outer×499 inner筛查中，强crossed vehicle/date随机效应下，iid-day bootstrap的六参数Bonferroni同时覆盖为`15/50=0.30`，Wilson 95%区间约`[0.191,0.438]`；pigeonhole为`46/50=0.92`，区间约`[0.812,0.968]`。这给出了iid日级方法失效的明确合成反例，并支持pigeonhole值得继续评估；但50次outer与499次inner尾部分辨率有限，`46/50`不是“通过”，更不是对真实数据依赖、覆盖率或总体推断有效性的证明。

## 明确未决项与停止点

下一步核心不是追加随机seed或扩大仿真，而是先决定三件事：

1. **收集机制与身份语义：** `vehicle token`是否代表可产生误差相关的同一物理车辆、日期共享对应何种共同冲击，以及人工two-way权重是否贴合真实抽样机制；现有复用图只提示依赖路径，不给出答案。
2. **主命题范围：** 研究只主张held-out ordinal association，还是必须证明H超越基础误差、动作数等因素的incremental信息；后者需要另行estimand和登记，不能由raw Spearman或分层图替代。
3. **策略充分性：** 待有获准的真实development结果后，再审查history-only策略是否训练充分、正控是否通过、固定预算曲线是否饱和；不能用当前合成“正关系”宣称真实模型存在可学性。

在上述决定前，本轮探索到此停止。保留toy反例、weighted-rank实现和两DGP初筛作为可复算候选证据，不把概念条款升级为可执行协议。

