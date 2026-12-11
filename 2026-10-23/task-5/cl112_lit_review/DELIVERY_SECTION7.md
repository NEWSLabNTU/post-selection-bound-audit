# 第7节完整交回

**最终交付，保留未核实项；未达到收敛。** A级55项：49篇全文及所提供附录已读，2篇正文已读但补充未取得，4项未取得全文；B级52项：49项直接阅读摘要及实验设定，2项仅出版方公开摘要/设定片段，1项仅摘要所述实验范围、详细设定未取得。两项Zenodo记录仍是书目身份未确认的风险候选，不能称55篇均已核实发表。

## 七文件路径及SHA-256

|文件（绝对路径）|SHA-256|
|---|---|
|[SEARCH_LOG.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/SEARCH_LOG.md)|`d9f234e98680ea89ddba291d0f90bab9d25775d941e96799f66291c2998f461b`|
|[PAPER_CARDS.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/PAPER_CARDS.md)|`1ae06796b2cd2e29f9e84537014be28915d4546f44817df6539a40f290b837be`|
|[CLAIM_OVERLAP_MATRIX.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/CLAIM_OVERLAP_MATRIX.md)|`15b7ba77a50b497ea0ee9e0fa8371cce44a19077c78226c5cf00cb4f0c3c0bb0`|
|[RED_FLAGS.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/RED_FLAGS.md)|`c34734e971e6ae8aa8eb8a734d4995c469a38857d9bcec44dff4f28a3cc98a93`|
|[GAPS_AND_ENTRY_POINTS.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/GAPS_AND_ENTRY_POINTS.md)|`df943390f279a1cdbf698df0eab120030b119bf4bd1bc46463bbedd3fc8d5641`|
|[UNVERIFIED.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/UNVERIFIED.md)|`4e90e3c3af0609bccea1306e2a1f837ac69f2312e1cf11c6bb18f7fbb7e1d621`|
|[REPORT_CL112.md](D:/Codex/2026-10-23/task-5/cl112_lit_review/REPORT_CL112.md)|`0e2e659098aa07582f0f0ef58b2d7032972b7fe8c74cbb195f6a5bd78e88f092`|

额外[A/B重新分级表](D:/Codex/2026-10-23/task-5/cl112_lit_review/AB_RECLASSIFICATION.md)与[A级进度表](D:/Codex/2026-10-23/task-5/cl112_lit_review/A_READING_PROGRESS.md)。

## 访问探测表全文

| 端点 | 时间（2026-11-08，UTC+08:00） | HTTP/工具返回 | 是否可用 |
|---|---|---|---|
| [arXiv摘要](https://arxiv.org/abs/2207.03586) | 13:07:35 | 200 | 是 |
| [arXiv全文](https://arxiv.org/pdf/2207.03586) | 13:07:35 | 200 | 是，有效PDF头 |
| [arXiv API（HTTP）](http://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [arXiv API（HTTPS）](https://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [S2前向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [S2网页](https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance) | 13:07:36 | 202，空响应 | 否 |
| [S2后向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [OpenReview首页](https://openreview.net) | 13:07:36 | 200 | 是 |
| [Google Scholar](https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction) | 13:07:36 | 200 | 未核验：转Google sgsync，非有效检索结果 |
| [OpenAlex关键词](https://api.openalex.org/works?search=CausalAgents&per-page=30) | 13:07:36 | 200 | 是 |
| [IEEE首页](https://ieeexplore.ieee.org) | 13:07:37 | 200 | 是 |
| [ACM首页](https://dl.acm.org) | 13:07:39 | 403 | 否 |
| [CVF首页](https://openaccess.thecvf.com) | 13:07:37 | 200 | 是 |
| [S2关键词](https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100) | 13:07:35—13:08:08 | 429 → 429 → 429 → 429 → 429 | 否 |
| [OpenAlex后向记录](https://api.openalex.org/works/W4401413975) | 13:08:08 | 200 | 是，referenced_works 42条 |
| [OpenAlex前向](https://api.openalex.org/works?filter=cites:W4401413975&per-page=30) | 13:08:09 | 200 | 是 |
| web.run 通用搜索 | 当日；工具未给具体时间戳 | 28组原分面均有返回；无HTTP/全网总命中数 | 搜索可用，不代表结果原站可用 |
| [作者原稿PDF](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 13:14:24 | 200，有效PDF，6页 | 是 |
| [KnowMTP OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) | 当日；工具未给具体时分秒 | browser verification | 该页不可用，未绕过 |
| [Ko出版记录](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz出版记录](https://doi.org/10.1016/j.inffus.2017.09.010) | 当日；工具未给具体时分秒 | 出版方直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |
| R3 [r3_public_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:20:37 | 200 | 是 |
| R3 [r3_public_arxiv_api](https://export.arxiv.org/api/query?search_query=all%3ACausalAgents&max_results=1) | 14:20:38 | 200 | 是 |
| R3 [r3_public_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:20:38 | 200 | 是 |
| R3 [r3_public_oa_citations](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_record](https://api.openalex.org/works/W4401413975) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:20:39 | 200 | 是 |
| R3 [r3_knowmtp](https://openaccess.thecvf.com/content/CVPR2026F/papers/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.pdf) | 14:26:06 | 200 | 是 |
| R3 [r3_know_openreview](https://openreview.net/pdf?id=UrAfgOOzMd) | 14:28:52 | 403 | 否 |
| R3 [r3_know_cvf_page](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html) | 14:28:52 | 200 | 是 |
| R3 [r3_know_supp](https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Bai_KnowMTP_A_Knowledge-Guided_CVPRF_2026_supplemental.pdf) | 14:28:53 | 200 | 是 |
| R3 [r3_resp_s2](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/IROS55552.2023.10341712?fields=title,year,venue,openAccessPdf,externalIds) | 14:29:45 | 200 | 是 |
| R3 [r3_resp_oa](https://api.openalex.org/works/https://doi.org/10.1109/IROS55552.2023.10341712) | 14:28:55 | 200 | 是 |
| R3 [r3_resp_ieee](https://ieeexplore.ieee.org/document/10341712) | 14:29:46 | 202 | 否 |
| R3默认沙箱网络 | 14:20:21 | arXiv摘要/PDF/API均DNS失败 | 环境限制；公开GET获准后均200，非必需源不可用 |
| R3网页检索 | 当日；工具未给时分秒 | 题名/作者/域名查询有返回；精确目标无匹配时另记 | 可用；不把无匹配当不可访问 |
| R4 [r4_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:47:48 | 200 | 是 |
| R4 [r4_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:47:48 | 200 | 是 |
| R4 [r4_arxiv_api](https://export.arxiv.org/api/query?search_query=all:CausalAgents&max_results=1) | 14:47:48 | 200 | 是 |
| R4 [r4_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:47:48 | 200 | 是 |
| R4 [r4_oa_record](https://api.openalex.org/works/W4401413975) | 14:47:49 | 200 | 是 |
| R4 [r4_oa_cites](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:47:49 | 200 | 是 |

## RED_FLAGS.md全文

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


## 矩阵后六段结论全文

**C1：单次输入动作的事后上限。** 最接近的三篇是 [Selective Social-Interaction](https://arxiv.org/abs/2506.18291)（§5/Table 2）、[Super Agents and Confounders](https://arxiv.org/abs/2604.03463)（§III/§V）和 [CausalAgents](https://arxiv.org/abs/2207.03586)（§3.3/4.1）。它们已分别做逐人单删后按真值挑最优、真值辅助有益子集归因、真实驾驶预测中的移除扰动。三篇未报告“冻结原生距离截断模型、固定K、含no-op的全部单删及同场景截断外单换、ego Top-1 ADE3s、全量nuPlan”组合。新读KnowMTP已在nuPlan/WOMD做top-K输入筛选，但整合训练、没有单动作oracle；其附录穷举的是K/R超参数。安全措辞是明确描述上述动作空间与度量；不能称首次发现删邻居有益或首次量化单删最优。新读FJMP附录L.1还比较固定模型的预测交互图与GT图，GP-Graph比较学习分组与真实分组oracle；都不是全动作ADE最优。Model-aware/CauseGuard等访问缺口及本轮3项新增意味着不能宣布该组合无人做过。

**C2：可部署选择器兑现多少oracle。** 最接近的三篇是 [Dynamic Model Selection](https://arxiv.org/abs/2511.00126)（p.4/7）、[FAT／ProxySelect](https://arxiv.org/abs/2606.31157)（§4.3/Table 3）和 [CBP](https://arxiv.org/abs/2104.09959)（§V-E/F）。前两者已做ORR或同输出候选集的oracle/selector比较；CBP已用历史MI选择输入并对照距离。尚需核对的差别是固定单次输入动作、同窗口/动作/日权重、dev锁定和封存车日确认的组合。KnowMTP（§4/5及附录A）进一步提供历史运动/安全驱动输入筛选先例，但无上限兑现率。按用户裁定，宽泛范式已确认有先例、不再主张新颖性；B级[ASlib](https://arxiv.org/abs/1506.02465)、[算法选择综述](https://arxiv.org/abs/1811.11597)、[Ko等](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz等综述](https://doi.org/10.1016/j.inffus.2017.09.010)只追溯SBS/VBS、closed gap和动态选择的来源。可以陈述具体对齐约束，不能称首次区分上限与可部署收益；FJMP的GT图和GP-Graph的GT组别也提醒：真实结构oracle、输出oracle与输入动作oracle须区分；未核实项和未收敛状态仍阻止排他性缺口结论。

**C3：删除、补入与条件随机超额。** 最接近的三篇是 [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304)（Appendix B）、[Self-Supervised Relevance Modelling](https://arxiv.org/abs/2606.10688)（§II-B）和 [Super Agents and Confounders](https://arxiv.org/abs/2604.03463)（§III-C/§V-A）。它们分别已有跨比赛随机替换、相对完全空场景的逐对象插入、归因排序插入曲线。#35的ADE是两次规划输出之间的距离，不能写成相对未来真值的预测收益。三篇未报告固定同一被删对象o、保留其余K−1输入时的空槽补入增量F，及相对同场景截断外候选精确均匀期望的F_excess。可以强调条件基线与候选来源；不能称首次比较删除/插入/随机替换，也不把算术分解称新方法。XHGP全文已核：固定模型解释子图保真目标是原模型输出，不是未来真值收益，也未给上述F_excess。以上仅为实读文献的具体差异。

**C4：学习删除作为竞争策略。** 最接近的三篇是 [Selective Social-Interaction](https://arxiv.org/abs/2506.18291)（§3/4.2/5）、[RDAR](https://arxiv.org/abs/2509.19789)（§3/5/Table 1）和 [Soft Attention](https://arxiv.org/abs/2106.15321)（§V/VI/VII）。它们已学习删减并对照不删、冻结驾驶策略后学习top-k并对照随机/距离、学习关闭整块社交输入。Selective的ADE .376→.377未改善；Soft Attention继续训练同时优化整模型，不能将改善全归于删除。三篇未覆盖“固定K至多单删、相对no-op净收益及相对均匀随机单删优势、封存车日确认”组合。安全定位是特定动作下的竞争策略；不能称首次学习删除、首次冻结后筛选或首次设随机筛选基线。Contextual Reliability（Table3/附录D）另已有ENP标注指导的agent删除增强与随机删除增强，但会重训；WOMD测试已人工删无关对象，不能写成ENP部署选择收益。未核#33仍是输入剪枝风险。

**C5：headroom、策略收益与最坏损失。** 最接近的三篇是 [Curb Your Attention](https://arxiv.org/abs/2410.07191)（§V-B/Fig.3）、[Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540)（§3.2/5/Appendix C）和 [Soft Attention](https://arxiv.org/abs/2106.15321)（§VII/VIII）。它们已指出忽略社交可显得完全鲁棒、单个非因果标签不保证联合移除无效且间接因果效应可能被低估、关闭社交仍可维持预测精度。Sim-to-Real逐个删除后重新模拟真值并比较因果效应，不是在固定真值下计算H。三篇未做vehicle-day聚合H与策略收益的排序关联，或同一单动作穷举空间上的L/H关系。安全定位是具体动作空间与统计单位上的描述性诊断；不能把敏感性理解为有效利用、把H大解释为可兑现、把相关解释为因果。AdvDO与RobustTraj全文已核，已做固定预测器连续历史扰动及近似最坏搜索；S-ATTack正文还有随机扰动和固定其他输出的交互诊断。它们没有同一离散动作空间上的有益H/最坏L；S-ATTack补充与CauseGuard未核，不能据此封口。

**C6：预登记、封存及相依处理。** 就本次已读预测评估，最接近的三个参照是 [CBP](https://arxiv.org/abs/2104.09959)（§IV/V）、[Soft Attention](https://arxiv.org/abs/2106.15321)（§VI）和 [Sim-to-Real Causal Transfer](https://arxiv.org/abs/2312.04540)（Appendix A/B）：分别报告留出评估/SEM、留一场景及五次重复均值SD、holdout与多种子结果。它们未报告“40个dev车日锁定、243个confirmation车日一次评估、日等权与同车同日相依处理”的完整协议；多seed变异不能替代按车日处理相依。按用户裁定，C6纪律已有先例，不再主张新颖性；可表述为所遵循的评估约束，不能称首次预登记、首次封存或据此声称方法创新。这里对具体组合的未见仅限实读范围，不把跨领域候选降B误写成已经排除所有先例。


## A级清单（含不可得风险候选）

|编号|题目|年份|状态|
|---|---|---|---|
|1|[Agent Prioritization for Autonomous Navigation](https://arxiv.org/abs/1909.08792)|2019（预印本）|全文及所提供附录已读|
|2|[Identifying Driver Interactions via Conditional Behavior Prediction](https://arxiv.org/abs/2104.09959)|2021|全文及所提供附录已读|
|3|[RAIN: Reinforced Hybrid Attention Inference Network for Motion Forecasting](https://arxiv.org/abs/2108.01316)|2021（预印本）|全文及所提供附录已读|
|4|[You Mostly Walk Alone: Analyzing Feature Attribution in Trajectory Prediction](https://arxiv.org/abs/2110.05304)|2021 预印本；ICLR 年份待出版方进一步核对|全文及所提供附录已读|
|5|[Importance is in your attention: agent importance prediction for autonomous driving](https://arxiv.org/abs/2204.09121)|2022（预印本）|全文及所提供附录已读|
|6|[CausalAgents: A Robustness Benchmark for Motion Forecasting using Causal Relationships](https://arxiv.org/abs/2207.03586)|2022 预印本；正式年份未以出版方核定|全文及所提供附录已读|
|8|[SIMMF: Semantics-aware Interactive Multiagent Motion Forecasting for Autonomous Vehicle Driving](https://arxiv.org/abs/2306.14941)|2023；实读 v2|全文及所提供附录已读|
|9|[Tracing the Influence of Predecessors on Trajectory Prediction](https://arxiv.org/abs/2308.05634)|2023（预印本）|全文及所提供附录已读|
|10|[Object Importance Estimation using Counterfactual Reasoning for Intelligent Driving](https://arxiv.org/abs/2312.02467)|2023；实读 v2 (2024)|全文及所提供附录已读|
|11|[Interpretable Interaction Modeling for Trajectory Prediction via Agent Selection and Physical Coefficient](https://arxiv.org/abs/2405.13152)|2024 预印本，实读 2025-06-28 v5|全文及所提供附录已读|
|12|[Snapshot: Towards Application-centered Models for Pedestrian Trajectory Prediction in Urban Traffic Environments](https://arxiv.org/abs/2409.01971)|2024 预印本／2025 WACVW|全文及所提供附录已读|
|13|[Curb Your Attention: Causal Attention Gating for Robust Trajectory Prediction in Autonomous Driving](https://arxiv.org/abs/2410.07191)|2024；实读 v2 (2025)|全文及所提供附录已读|
|14|[Scene-Aware Explainable Multimodal Trajectory Prediction](https://arxiv.org/abs/2410.16795)|2024（预印本）|全文及所提供附录已读|
|15|[Co-MTP: A Cooperative Trajectory Prediction Framework with Multi-Temporal Fusion for Autonomous Driving](https://arxiv.org/abs/2502.16589)|2025；实读 v3|全文及所提供附录已读|
|16|[IMPACT: Behavioral Intention-aware Multimodal Trajectory Prediction with Adaptive Context Trimming](https://arxiv.org/abs/2504.09103)|2025；实读 v4 (2026)|全文及所提供附录已读|
|17|[ProxySPEX: Inference-Efficient Interpretability via Sparse Feature Interactions in LLMs](https://arxiv.org/abs/2505.17495)|2025；实读v2|全文及所提供附录已读|
|18|[Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](https://arxiv.org/abs/2506.18291)|2025|全文及所提供附录已读|
|19|[RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](https://arxiv.org/abs/2509.19789)|2025|全文及所提供附录已读|
|20|[Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://arxiv.org/abs/2511.00126)|2025|全文及所提供附录已读|
|21|[V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction](https://arxiv.org/abs/2511.17941)|2025|全文及所提供附录已读|
|22|[Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction](https://arxiv.org/abs/2604.03463)|2026|全文及所提供附录已读|
|23|[Not All Agents Matter: From Global Attention Dilution to Risk-Prioritized Game Planning](https://arxiv.org/abs/2604.05449)|2026（预印本）|正文已读；补充未取得，深度未完成|
|24|[Rethinking Foundation Model Collaboration: Enhancing Specialized Models through Proxy Task Reasoning](https://arxiv.org/abs/2606.31157)|2026|全文及所提供附录已读|
|30|[CaDeT: a Causal Disentanglement Approach for Robust Trajectory Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/papers/Pourkeshavarz_CaDeT_a_Causal_Disentanglement_Approach_for_Robust_Trajectory_Prediction_in_CVPR_2024_paper.pdf)|2024|全文及所提供附录已读|
|31|[Load-Aware Agent Selection via Delay Prediction in V2X Cooperative Perception](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf)|2026（作者稿）|全文及所提供附录已读|
|32|[Interpretable Trajectory Prediction for Autonomous Vehicles via Counterfactual Responsibility](https://doi.org/10.1109/IROS55552.2023.10341712)|2023（API 年份）|全文未取得；保留A，不作全文排除|
|33|[Enhancing pedestrian trajectory prediction with dynamic interaction pruning and dual-path encoding](https://doi.org/10.1007/s13042-025-02973-7)|2026（API 年份）|全文未取得；保留A，不作全文排除|
|34|[PlanT: Explainable Planning Transformers via Object-Level Representations](https://arxiv.org/abs/2210.14222)|2022（API 年份）|全文及所提供附录已读|
|35|[Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://arxiv.org/abs/2606.10688)|2026|全文及所提供附录已读|
|37|[Contextual Reliability: When Different Features Matter in Different Contexts](https://arxiv.org/abs/2307.10026)|2023（API 年份）|全文及所提供附录已读|
|39|[Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://arxiv.org/abs/2304.01895)|2023（API 年份）|全文及所提供附录已读|
|40|[Multi-agent trajectory prediction with adaptive perception-guided transformers](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/itr2.12502)|2024|全文及所提供附录已读|
|41|[KnowMTP: A Knowledge-Guided Framework for Multi-Agent Trajectory Prediction in Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html)|2026|全文及所提供附录已读|
|45|[SmartRefine: A Scenario-Adaptive Refinement Framework for Efficient Motion Prediction](http://arxiv.org/abs/2403.11492v2)|2024|全文及所提供附录已读|
|46|[A Player Selection Network for Scalable Game-Theoretic Prediction and Planning (PSN Game)](https://arxiv.org/abs/2505.00213)|2025首版；2026 v3|全文及所提供附录已读|
|47|[Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation](https://doi.org/10.5281/zenodo.23266552)|2026|全文未取得；保留A，不作全文排除|
|48|[CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift](https://doi.org/10.5281/zenodo.23261308)|2026|全文未取得；保留A，不作全文排除|
|50|[Physics-Guided Interaction Sparsification for Efficient Ego Trajectory Prediction](https://doi.org/10.47001/irjiet/2026.106001)|2026|全文及所提供附录已读|
|51|[PLMT-Net: A Physics-Aware Lightweight Network for Multi-Agent Trajectory Prediction in Interactive Driving Scenarios](https://doi.org/10.3390/drones9120826)|2025|全文及所提供附录已读|
|52|[Trajectory prediction via proposal guided transformer with out way attention](https://doi.org/10.1038/s41598-025-97244-4)|2025|全文及所提供附录已读|
|55|[Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs](https://arxiv.org/abs/2606.26424)|2026|全文及所提供附录已读|
|56|[Human Trajectory Prediction via Counterfactual Analysis](https://arxiv.org/abs/2107.14202)|2021|全文及所提供附录已读|
|57|[SocialCircle+: Learning the Angle-based Conditioned Interaction Representation for Pedestrian Trajectory Prediction](http://arxiv.org/abs/2409.14984v1)|2024|全文及所提供附录已读|
|58|[Learning Adaptive Neighborhoods for Graph Neural Networks](http://arxiv.org/abs/2307.09065v1)|2023|全文及所提供附录已读|
|59|[Soft Attention: Does it Actually Help to Learn Social Interactions in Pedestrian Trajectory Prediction?](https://arxiv.org/abs/2106.15321)|2021|全文及所提供附录已读|
|60|[Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations](https://arxiv.org/abs/2312.04540)|2023首版；CVPR 2025|全文及所提供附录已读|
|61|[Towards explainable motion prediction using heterogeneous graph representations](https://doi.org/10.1016/j.trc.2023.104405)|2023|全文及所提供附录已读|
|64|[EdgeVTP: Exploration of Latency-efficient Trajectory Prediction for Edge-based Embedded Vision Applications](https://doi.org/10.48550/arxiv.2604.16783)|2026|全文及所提供附录已读|
|67|[Efficient Dense Crowd Trajectory Prediction Via Dynamic Clustering](http://arxiv.org/abs/2603.18166v2)|2026|全文及所提供附录已读|
|68|[An Interpretable and Edge Deployable Spatio-Temporal Trajectory Prediction for Autonomous Driving](https://doi.org/10.3390/s26154692)|2026|全文及所提供附录已读|
|69|[FJMP: Factorized Joint Multi-Agent Motion Prediction over Learned Directed Acyclic Interaction Graphs](https://doi.org/10.1109/cvpr52729.2023.01321)|2023|全文及所提供附录已读|
|82|[AdvDO: Realistic Adversarial Attacks for Trajectory Prediction](https://arxiv.org/abs/2209.08744)|2022|全文及所提供附录已读|
|83|[Learning Pedestrian Group Representations for Multi-modal Trajectory Prediction](https://arxiv.org/abs/2207.09953)|2022|全文及所提供附录已读|
|84|[Robust Trajectory Prediction against Adversarial Attacks](https://arxiv.org/abs/2208.00094)|2022|全文及所提供附录已读|
|85|[Are socially-aware trajectory prediction models really socially-aware?](https://arxiv.org/abs/2108.10879)|2021|正文已读；补充未取得，深度未完成|
