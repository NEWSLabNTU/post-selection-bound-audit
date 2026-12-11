# CL112 红旗（最终交付）

**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。

高度重叠去重后为7篇；另有#47/#48两项疑似，未读全文。高度重叠指下述核心子主张，非整个C1–C6组合相同。没有已读论文被判为整个组合完全相同；不能据此排除先例。

1. **Selective Social-Interaction：C1/C4 高度重叠。** [原文，2025](https://arxiv.org/abs/2506.18291)，§5/Table 2、PDF p.4 已逐人单删并按真值选择最优，ADE .376→.314。引文：“masking each person one at a time and selecting the prediction with the highest accuracy for each test scene.” §3/4.2 另有学习删除，与不删比较的 ADE .376→.377，未兑现精度改善。已覆盖单删 oracle 和学习删减竞争的宽泛主张；缺固定 K 同场景截断外单换、随机单删优势和封存车日兑现，oracle 是否含 no-op 未明确。

2. **Dynamic Model Selection：C2 宽泛范式高度重叠。** [原文，2025](https://arxiv.org/abs/2511.00126)，p.4 定义 ORR，p.7 报 nuPlan-mini 三专家选择兑现 57.8%。引文：“ORR measures the percentage of the total ‘Oracle Gap’ that our learned gate successfully closes”。已覆盖 oracle gap 与选择器兑现比例；动作是选专家输出，非输入 agent。主结果用调参/早停的 validation，正文/附录配置及部分表格数值矛盾，不能当独立封存确认的证据。

3. **FAT／ProxySelect：C2 宽泛范式高度重叠。** [Rethinking Foundation Model Collaboration，2026](https://arxiv.org/abs/2606.31157)，§4.3/Table 3、PDF p.6 在同一候选集比较随机、confidence、heuristic、LoRA selector 和 GT oracle。引文：“the oracle is a non-deployable upper bound over the same candidate set.” 轨迹 ADE：specialist 1.339、selector .812、oracle .594。附录 B.2 明确未来真值不展示给 selector。已覆盖上限与可部署选择的直接对照；对象是 HPNet 输出模态与扰动候选，不是输入 agent。未见封存按日协议，ECCV 2026 身份未核实。

4. **RDAR：C4 冻结模型后学习筛选并比较随机，高度重叠。** [原文，2025](https://arxiv.org/abs/2509.19789)，§1/p.2：“The RDAR scoring policy is trained in the loop with a frozen, pre-trained driving policy and a simulator.” §5/Table 1 有 random-k、closest-k、attribution、不筛选。已覆盖冻结模型后学习 agent 筛选的核心思想；不同在闭环奖励、top-k 多删，非 ego ADE 单删、无穷举 H 或 F_excess。k=10 碰撞率 .77% 仍高于不筛选 .68%。

5. **Curb Your Attention：C5 敏感性解释核心高度重叠。** [原文，2024 预印本，实读 v2](https://arxiv.org/abs/2410.07191)，§V-B/Fig.3、PDF p.5：“For instance, for a socially ignorant (zero sparsity), we can achieve 100% robustness, but this is not favorable.” 已明确指出忽略社交也能获得完全删除鲁棒性。它没有日级 H/L 分析，Δ-metric 是绝对误差变化而非有符号净收益，整体模型需训练；不能把这些差异扩展成“此前没人区分鲁棒性和有效利用”。

6. **C1/C3 的宽泛子主张已有，整体各判部分重叠。** [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304) 的 Appendix B、p.13：“we replace it by a random agent from another game and average over multiple replacements.” 这是跨比赛随机替换，不是同场景截断外精确均匀补入。[Super Agents and Confounders](https://arxiv.org/abs/2604.03463) 的 §III/§V 已以真值辅助 Shapley 找有益子集并做插入曲线；不是单次合法动作穷举。[CausalAgents](https://arxiv.org/abs/2207.03586) 的 §3.4/4.1/Appendix L 已报告删除可改善也可恶化、并检验因果/非因果敏感性。不能称首次量化有益上下文、首次比较删除/随机替换或首次发现不相关邻居有害。

7. **C2 输入选择的近邻先例不能省略，均为部分重叠。** [CBP](https://arxiv.org/abs/2104.09959) §V-E/F 已以历史 MI 选输入并比较距离；[Snapshot](https://arxiv.org/abs/2409.01971) §3.3/4.3 固定 7 邻居，风险选择 ADE .548 对距离 .565；[ASPILin](https://arxiv.org/abs/2405.13152) §III-B/Table III/V 有固定四类邻居与预测/真值车道比较；[IMPACT](https://arxiv.org/abs/2504.09103) §III/IV 有意图引导 top-24 agent/top-192 map 裁剪，但整体训练并改变参数量。它们未覆盖 CL112 完整协议，历史风险选择或预算剪枝思想本身不能主张新颖。

8. **疑似，未读全文：#47 Model-aware与#48 CauseGuard仍只有禁运线索。** [Model-aware概念记录](https://doi.org/10.5281/zenodo.23266552)的OpenAlex摘要描述冻结预测器、leave-one-agent-out蒸馏、锁定K与子集oracle；[CauseGuard概念记录](https://doi.org/10.5281/zenodo.23261308)描述历史/探针归因、机制扰动及recording推断。2026-11-08再次用完整题名、CauseGuard及作者Peisen Yang／Yang Peisen检索：arXiv API三组均0；网页和OpenReview域名限定搜索未找到匹配公开稿，也未定位可确认的作者论文主页；ORCID页面为动态壳，不能据此声称作者没有其他作品。[Model-aware版本23266553](https://zenodo.org/records/23266553)及[CauseGuard版本23261309](https://zenodo.org/records/23261309)的公开API仍是软件记录、空文件列表、禁运至2027-10-09；另两条旧记录23261714/23255636均410。以上不能证明论文不存在，更不能引用摘要数值作已核实结果。两项保留A，可能限制C1/C2/C5/C6；未绕过禁运。

9. **KnowMTP全文已核：C1/C2/C4部分重叠。** [CVF正式全文与补充材料](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html)，§4.1/p.4：“only the historical states of the most relevant agents are fed into the model.” 已做历史状态/安全嵌入驱动top-K筛选，WOMD与nuPlan评估；附录A最终K=5或10，穷举K/R超参数。§4.4使用原损失训练整合基线，不能当作冻结预测器上的逐窗口单动作oracle；没有F_excess、随机单删净优势或封存车日兑现。安全分支按安全嵌入相似度选，不应简化为直接挑碰撞风险最高。它已封掉“首次历史风险筛选输入”的宽泛说法。

10. **Self-Supervised Relevance：C3部分重叠，空基线插入已有。** [原文2026](https://arxiv.org/abs/2606.10688)，§II-B/p.2：“Instead, we selectively add each object to an empty reference scenario.” 它逐对象加入空场景，用Autoware两条规划轨迹的ADE作相关性，随后训练LightGBM；不是相对未来真值的误差改善，数据中的对象未来由SUMO模拟获得。已覆盖空场景插入及离线干预监督回归；未覆盖保留K−1邻居的条件补入或精确随机超额。

11. **Soft Attention与Sim-to-Real：C5解释核心高度重叠。** [Soft Attention，2021](https://arxiv.org/abs/2106.15321)，§VII-c/p.5：“The attention gate is consistently set to zero whereas the trajectory gate always keeps its original value of one.” 随机社交输入、全社交门关闭均未降低其预测精度；模型仍训练，非冻结逐人删除。[Sim-to-Real，2023首版／CVPR2025](https://arxiv.org/abs/2312.04540)，Appendix C/p.16：“we remove only one agent at a time.” §3.2/5说明间接因果效应及单体/群体移除不一致会改变鲁棒性解释。两者均未给日级H/L，但相关解释不能主张首次。

12. **#32维持未核；对抗扰动先例已读。** [Counterfactual Responsibility](https://doi.org/10.1109/IROS55552.2023.10341712)仍未取得全文，保持此前来源和判断，不再追查。[AdvDO](https://arxiv.org/abs/2209.08744)正文与附录A–C、[RobustTraj](https://arxiv.org/abs/2208.00094)正文与附录A/B已读；已覆盖固定预测器历史输入扰动与近似最坏损失。RobustTraj §5.1/p.6：“We evaluate the model’s performance on both clean and adversarial data.” [S-ATTack](https://arxiv.org/abs/2108.10879)§3.1.2/p.4：“all agents are considered as the candidate agent one by one.” 它还有随机Gaussian扰动对照，但补充材料未取得。三者是连续攻击/碰撞或预测误差目标，未提供固定K的全部单删/同场景单换H和条件随机补入。均记部分重叠，不扩大为完整C5相同。

#33动态交互剪枝全文仍不可得；GameAD及S-ATTack补充未取得。具体组合只能说“在实读范围未见”，不能说“文献已证明无人做过”。跨领域条目按用户裁定为B，逐项理由见AB_RECLASSIFICATION.md；降级不是排除所有先例。最后一轮新增3项A，因此未收敛，依用户只做一轮的边界结束检索。

说明：这是最终状态同步副本；此前停止点快照保留在raw/pre_r4_INTERIM_RED_FLAGS.md，未追认P1/P2曾全部完成。
