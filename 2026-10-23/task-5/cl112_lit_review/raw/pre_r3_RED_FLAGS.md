# CL112 红旗（规模停止报告）

81 项 A 级候选中 20 篇全文已读、61 项待核实；未达到检索收敛。以下“高度重叠”指明示的核心子主张，不表示整个 C1–C6 组合相同。未读项只报疑似，最高暂记部分重叠（未读全文）。没有已读论文被判为整个组合“完全相同”，但不能据此排除先例。

1. **Selective Social-Interaction：C1/C4 高度重叠。** [原文，2025](https://arxiv.org/abs/2506.18291)，§5/Table 2、PDF p.4 已逐人单删并按真值选择最优，ADE .376→.314。引文：“masking each person one at a time and selecting the prediction with the highest accuracy for each test scene.” §3/4.2 另有学习删除，与不删比较的 ADE .376→.377，未兑现精度改善。已覆盖单删 oracle 和学习删减竞争的宽泛主张；缺固定 K 同场景截断外单换、随机单删优势和封存车日兑现，oracle 是否含 no-op 未明确。

2. **Dynamic Model Selection：C2 宽泛范式高度重叠。** [原文，2025](https://arxiv.org/abs/2511.00126)，p.4 定义 ORR，p.7 报 nuPlan-mini 三专家选择兑现 57.8%。引文：“ORR measures the percentage of the total ‘Oracle Gap’ that our learned gate successfully closes”。已覆盖 oracle gap 与选择器兑现比例；动作是选专家输出，非输入 agent。主结果用调参/早停的 validation，正文/附录配置及部分表格数值矛盾，不能当独立封存确认的证据。

3. **FAT／ProxySelect：C2 宽泛范式高度重叠。** [Rethinking Foundation Model Collaboration，2026](https://arxiv.org/abs/2606.31157)，§4.3/Table 3、PDF p.6 在同一候选集比较随机、confidence、heuristic、LoRA selector 和 GT oracle。引文：“the oracle is a non-deployable upper bound over the same candidate set.” 轨迹 ADE：specialist 1.339、selector .812、oracle .594。附录 B.2 明确未来真值不展示给 selector。已覆盖上限与可部署选择的直接对照；对象是 HPNet 输出模态与扰动候选，不是输入 agent。未见封存按日协议，ECCV 2026 身份未核实。

4. **RDAR：C4 冻结模型后学习筛选并比较随机，高度重叠。** [原文，2025](https://arxiv.org/abs/2509.19789)，§1/p.2：“The RDAR scoring policy is trained in the loop with a frozen, pre-trained driving policy and a simulator.” §5/Table 1 有 random-k、closest-k、attribution、不筛选。已覆盖冻结模型后学习 agent 筛选的核心思想；不同在闭环奖励、top-k 多删，非 ego ADE 单删、无穷举 H 或 F_excess。k=10 碰撞率 .77% 仍高于不筛选 .68%。

5. **Curb Your Attention：C5 敏感性解释核心高度重叠。** [原文，2024 预印本，实读 v2](https://arxiv.org/abs/2410.07191)，§V-B/Fig.3、PDF p.5：“For instance, for a socially ignorant (zero sparsity), we can achieve 100% robustness, but this is not favorable.” 已明确指出忽略社交也能获得完全删除鲁棒性。它没有日级 H/L 分析，Δ-metric 是绝对误差变化而非有符号净收益，整体模型需训练；不能把这些差异扩展成“此前没人区分鲁棒性和有效利用”。

6. **C1/C3 的宽泛子主张已有，整体各判部分重叠。** [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304) 的 Appendix B、p.13：“we replace it by a random agent from another game and average over multiple replacements.” 这是跨比赛随机替换，不是同场景截断外精确均匀补入。[Super Agents and Confounders](https://arxiv.org/abs/2604.03463) 的 §III/§V 已以真值辅助 Shapley 找有益子集并做插入曲线；不是单次合法动作穷举。[CausalAgents](https://arxiv.org/abs/2207.03586) 的 §3.4/4.1/Appendix L 已报告删除可改善也可恶化、并检验因果/非因果敏感性。不能称首次量化有益上下文、首次比较删除/随机替换或首次发现不相关邻居有害。

7. **C2 输入选择的近邻先例不能省略，均为部分重叠。** [CBP](https://arxiv.org/abs/2104.09959) §V-E/F 已以历史 MI 选输入并比较距离；[Snapshot](https://arxiv.org/abs/2409.01971) §3.3/4.3 固定 7 邻居，风险选择 ADE .548 对距离 .565；[ASPILin](https://arxiv.org/abs/2405.13152) §III-B/Table III/V 有固定四类邻居与预测/真值车道比较；[IMPACT](https://arxiv.org/abs/2504.09103) §III/IV 有意图引导 top-24 agent/top-192 map 裁剪，但整体训练并改变参数量。它们未覆盖 CL112 完整协议，历史风险选择或预算剪枝思想本身不能主张新颖。

8. **疑似，未读全文：两项 Zenodo 线索非常接近，但书目身份未确认。** [Model-aware neighbor selection](https://doi.org/10.5281/zenodo.23266552) 的 OpenAlex 摘要描述冻结预测器、leave-one-agent-out 蒸馏、validation 锁定 K、穷举子集对照；[CauseGuard](https://doi.org/10.5281/zenodo.23261308) 描述历史/探针归因、机制变化和按 recording 推断。它们可能直接限制 C1/C2/C5/C6。公开 Zenodo API 实际返回软件记录，文件为空且 embargo 至 2027-10-09；不能称为已核实论文或引用摘要数值作结果。Model-aware 另一候选记录 23261714 返回 410。两项各计一个去重 A 候选，版本/概念别名不另计；未绕过禁运。

9. **疑似，未读全文：KnowMTP 是直接输入重组风险项。** [2026 正式记录](https://doi.org/10.1109/CVPRF71909.2026.00099)、[作者页](https://ryanlu32.github.io/)、[OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) 提供基于驾驶安全/行为知识重组 MTP 输入的线索。OpenReview 要求 browser verification；其他合法来源获取流程未完成。不能使用二手摘要的冻结/top-k/收益数字作已核实结论，亦不能在全文未读时宣布 C1/C2 的输入选择缺口。

10. **疑似，未读全文：F7/C3/C6 仍有直接先例风险。** [Oracle Gap and Signal Fidelity](https://arxiv.org/abs/2607.17531)、[Opportunity Is Not Realizability](https://arxiv.org/abs/2608.08265)、[Picking the Right Image to Classify](https://arxiv.org/abs/2608.16198)、[Partition Scores Are Not System Scores](https://arxiv.org/abs/2609.13785)、[When Learned Context Planning Fails to Beat Strong Retrieval](https://arxiv.org/abs/2609.26976) 的摘要分别涉及固定池 oracle/harm、可实现路由与选择有效推断、冻结模型的输入选择、部署效用差距、未触碰测试集上的 router。PDF 已下载但未读完，不是全文不可获取。[Deletion and Insertion Tests](https://arxiv.org/abs/2205.12423) 摘要涉及随机顺序 AUC 期望；[Beyond the Leaderboard](https://arxiv.org/abs/2609.22582) 摘要明确预登记跨域检验。它们保留 A 级，因规模停止未完成，不能仅因跨领域排除。

11. **疑似，未读全文：新检索到的删除/诊断工作。** [Let LiDAR Decide Where to Look](https://arxiv.org/abs/2610.40935) 摘要明确报告随机删 75% token 优于 dense 模型；[Soft Attention: Does it Actually Help…](https://arxiv.org/abs/2106.15321) 摘要包含随机噪声替代社交输入和 L0 门控剪掉交互；[Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540) 摘要直接质疑非因果鲁棒性解释；[Select2Col](https://doi.org/10.1109/tvt.2024.3390414) 摘要明确学习排除可能有害的协作者。这些线索可能收缩 C4/C5；尚不能判正式高度重叠，也不能当作已证实的收益数字。

新增四篇 B 级只追溯范式来源，不计入 A/80，也不凭摘要升级为高度重叠。所有疑似项及其获取/阅读状态均保留在 UNVERIFIED.md；“待核实”不等于“确认无重叠”。
