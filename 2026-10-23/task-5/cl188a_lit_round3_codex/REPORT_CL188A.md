# CL188A 第三轮定向文献检索报告

检索日期：2026-11-14；时区 Asia/Taipei（UTC+08:00）。执行：Codex，单会话，无子代理。

任务书：PROMPT_CL188A_lit_round3_codex.md  
已核验任务书 SHA-256：`e365ea803765993f7bbf0d67d358b5f0a8c19a4c210ee9be1740592584488b0a`。

## 1. 一页结论

本表中的“高”仅指相应子问题，不表示整套 CL188A 设定已被覆盖。“部分”明确保留动作、度量或部署条件的差别。已知工作列为版本/公开状态核查，不把其旧实验算成本轮新发现。

| 主题 | 高重叠与部分重叠；已做到哪里 |
|---|---|
| **T1 补入或替换** | **部分：Super Agents** 在冻结模型上从对象子集逐步插入对象并测误差；这是原候选集合的重建，不是从距离/数量上限外找同场景对象来单换。在本轮限定检索内，未核实后者的直接实验。[正文 §III–V](https://arxiv.org/html/2604.03463v2) |
| **T2 效应可分解性** | **高（跨领域方法）：In-context Example Selection、Data Curation Alone** 拟合元素主效应线性代理，并用未见上下文验证；**部分：RepoShapley** 以单元素效应构造非线性集合代理并做有限组合验证。均不等于已验证驾驶对象 swap 的“删除项＋补入项”及其残差。[Nguyen/Wong §3.1、8.1](https://arxiv.org/html/2302.11042v2)、[Chang/Jia §3.2、A.3](https://arxiv.org/html/2212.10378)、[RepoShapley §3.3](https://aclanthology.org/2026.findings-acl.505.pdf) |
| **T3 跨种子/模型一致性** | **高：Super Agents** 检查训练种子间对象影响符号的一致性；**高但仅项目页：Beyond Accuracy** 报告跨架构排名及训练种子核查。两者可核实内容都不能直接回答“模型 A 选出的最佳修改在 B 上保留多少收益”。[Super Agents §V-B](https://arxiv.org/html/2604.03463v2)、[Beyond Accuracy F1](https://beyond-accuracy.github.io/) |
| **T4 事后最优与部署选择的差距** | 驾驶领域本轮**未核实直接量化兑现比例**的新增工作；**部分：Super Agents** 的真值评价下有利子集与学习式 bottleneck 是诊断性近邻，但不是相同冻结模型、相同预算下的历史选择器兑现率。**跨领域部分：RepoShapley** 有有限候选 oracle 和蒸馏选择器，部署生成器经过微调。[Super Agents §V-A/C](https://arxiv.org/html/2604.03463v2)、[RepoShapley §3.3–3.4、附录 C.2](https://aclanthology.org/2026.findings-acl.505.pdf) |
| **T5 对称性/零参照** | **部分：Beyond Accuracy** 比较高/随机/低排名对象组删除；**部分：Super Agents** 有无对象基线、随机影响符号一致性参照及种子波动。它们不是同时给出“最佳单删收益—最坏单删损失—随机单次编辑完整分布”的同一套实验。[项目页 Validated before use](https://beyond-accuracy.github.io/)、[Super Agents §V](https://arxiv.org/html/2604.03463v2) |
| **T6 非驾驶同构问题** | 只保留 **In-context Example Selection（高：线性效应、跨模型重要性）**、**Data Curation Alone（高：代理检验；部分：跨模型共享选择）**、**RepoShapley（部分：有限检索集合、交互代理、oracle/蒸馏）**。没有把多骨干分别跑实验等同于编辑收益迁移。[三篇原文：1](https://arxiv.org/html/2302.11042v2)、[2](https://arxiv.org/html/2212.10378)、[3](https://aclanthology.org/2026.findings-acl.505.pdf) |

**更新要点：** Super Agents 有 2026-10-22 v2，但所核对的插入、跨种子实验已经出现在 v1；Beyond Accuracy 项目页仍标注 Paper (soon)，本轮没有取得公开正文；CauseGuard 的同名 23261309 页面仍显示文件禁运至 2027-10-09；23266553 原记录无法通过工具读取，解除禁运状态不能判定。RepoShapley 有 2026 年 7 月正式出版记录，但 arXiv 最新版本仍为 4 月，不把它描述为 6 月后首次提出的方法。[版本历史](https://arxiv.org/abs/2604.03463)、[Beyond Accuracy](https://beyond-accuracy.github.io/)、[CauseGuard 元数据](https://zenodo.org/records/23261309)、[RepoShapley 出版记录](https://aclanthology.org/2026.findings-acl.505/)

**边界：** 以上“未核实”限于第 4 节查询及实际可访问正文。OpenAlex、Semantic Scholar 接口和部分 Zenodo 页面不可访问；OpenReview 出现验证挑战后停止。未宣称达到每主题连续十篇的饱和条件，也不据此声称“无人做过”。

## 2. 论文卡片

证据等级：“全文”指已读取原论文正文中的相关方法、实验和指定附录，不代表逐页精读全部参考文献；“项目页”与“摘要/元数据”不用于引用论文性能数字。重叠等级是本轮按任务定义作出的判断。

### C1. Super Agents and Confounders: Influence of surrounding agents on vehicle trajectory prediction

- **作者/发表：** Daniel Jost、Luca Paparusso、Martin Stoll、Jörg Wagner、Raghu Rajan、Joschka Bödecker；2026，IROS（arXiv 著录）。[记录与版本](https://arxiv.org/abs/2604.03463)，[v1 正文](https://arxiv.org/html/2604.03463v1)，[v2 正文](https://arxiv.org/html/2604.03463v2)。
- **做了什么：** 对冻结预测器的输入对象子集计算基于真值评价的 Shapley 影响，排序插入并区分有利/有害对象；比较训练种子间影响符号。数据为 nuScenes、WOMD；模型含 QEANet、LAformer、MTR、EDA、BeTop。归因使用 NLL，预测评价另含 minADE、minFDE 等（§III–V）。
- **重叠：** T3 **高**；T1、T4、T5 **部分**。种子一致性是直接实验；插入来自已有候选池。Shapley 边际归因本身没有验证 T2 的 swap 加性。未见从 cap 外单换或跨模型最佳编辑收益矩阵。
- **数字锚点：** v2 Table I / §V-A，QEANet 的 minADE10：All 1.053±0.010，Super 0.961±0.012，None 1.116±0.014；这不是 Top-1 三秒 ADE，也不是最佳单删收益。
- **新在哪里/证据：** **全文**。10 月 v2 更新可确认；核对的主实验表项与 v1 一致，变化包括 IB→CIB 用语及表注澄清。不能把插入曲线或训练种子分歧计为 10 月新增结果。

### C2. Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting

此卡仅落实任务书要求的已知工作状态核查，**不计为已证明新增的论文内容**。

- **作者/发表：** Geonyeong Park、Byounghun Park、Nayoung Kim、Kyungmin Kim、Soonmin Hwang；2026，NeurIPS E&D Track（项目与实验室页面著录）。[项目页](https://beyond-accuracy.github.io/)，[实验室出版页](https://ircv.hanyang.ac.kr/publications/)。
- **做了什么：** AV2/WOMD 上逐一 mask 对象（坐标清零、valid 关闭），比较 minADE6 变化；项目明确展示 AutoBot、Wayformer、DeMo，并称覆盖多个架构。比较模型间 LOO 排名、训练种子、注意力与人工因果对象标签。
- **重叠：** T3 **高但证据仅项目页**；T5 **部分**（高/随机/低排名对象组删除）。dummy injection 检查排名稳定性，未构成 T1 的截断外真实对象补入/替换实验证据。
- **针对性答案：** 正文链接仍为 Paper (soon)；未核实公开正文。页面没有报告最佳单删收益汇总；其正 LOO 值表示删除后误差增大，与任务书“收益”符号相反，top-1 reliance 不能直接读成最佳删除。跨模型一致性：有；编辑收益迁移：页面未展示。
- **证据/新增：** **项目页**，未引用其性能数字。旧题名 Right Results, Wrong Reasons 仍见作者页面/搜索索引，当前项目为上述题名；缺少前轮页面快照，不能确定哪些实验描述是新增。

### C3. RepoShapley: Shapley-Enhanced Context Filtering for Repository-Level Code Completion

- **作者/发表：** Yu Huo、Kun Zeng、Siyu Zhang、Yuquan Lu、Cheng Yang、Yifu Guo、Xiaoying Tang；Findings of ACL 2026，7 月，pp.10390–10412。[出版页](https://aclanthology.org/2026.findings-acl.505/)，[正文](https://aclanthology.org/2026.findings-acl.505.pdf)，[arXiv 版本史](https://arxiv.org/abs/2601.03378)。
- **做了什么：** 从固定检索候选池过滤代码片段；冻结生成器离线探测单片段真值 log-likelihood 增量，构造 sigmoid(单片段带符号效应之和) 的集合代理；其 Shapley 值仅对代理精确。再用冻结生成器验证有限组合，按 ES、EM 选标签并蒸馏。
- **数据/模型：** RepoEval、CrossCodeEval、CrossCodeLongEval；StarCoderBase、CodeLlama；EM、编辑相似度及部分任务功能指标（§4.1）。
- **重叠：** T2/T4/T6 **部分**。实测代理/验证模块消融与 oracle，但没有驾驶 swap 加性检验；有限候选 oracle 不是全子集最优，推理模型经微调。多骨干结果不是源模型编辑向目标模型迁移。反向保留被丢弃片段的诊断与 T5 部分相近。
- **证据/日期：** **全文**，§3.3–3.4（pp.10393–10396）、附录 C.2、C.5–C.6。arXiv v2 为 2026-04-17；7 月是出版日期，未核实 6 月后新方法修订。

### C4. In-context Example Selection with Influences

- **作者/发表：** Tai Nguyen、Eric Wong；2023 arXiv 预印本，所读版本 v2（6 月 5 日）；未核实会议发表。[版本记录](https://arxiv.org/abs/2302.11042)，[v2 正文](https://arxiv.org/html/2302.11042v2)。
- **做了什么：** 冻结 LLM，对固定 k-shot 上下文抽样，按验证表现估计正负示例影响；另拟合带存在指示变量的线性 datamodel。包含 SuperGLUE 等分类/多选任务，以及 OPT、GPT-NeoX、LLaMA 等模型；度量为准确率、代理预测相关及重要示例重合。
- **重叠：** T2/T6 **高的方法类比**：§3.1 写出线性主效应模型，§8.1 用未见子集检验预测相关，而非只提出加性假设。T3 的跨模型重要性比较 **高的方法类比**（§4.2），但不是同架构训练种子或选定单 swap 的收益迁移。正/负/随机示例比较与 T5 **部分**重叠（§3.3、4.3）。
- **边界/证据：** **全文**。未核实专门的“删除 i＋补入 j”残差实验；不把线性拟合成功推广到所有输入集合。因高度对应 T2/T3 而保留这篇较早论文。作者主页另有同名稿链接，本卡严格限于所读 arXiv v2，不合并不同稿件的实验。

### C5. Data Curation Alone Can Stabilize In-context Learning

- **作者/发表：** Ting-Yun Chang、Robin Jia；ACL 2023 长文，pp.8123–8144。[出版页](https://aclanthology.org/2023.acl-long.452/)，[全文](https://arxiv.org/html/2212.10378)。
- **做了什么：** 固定 k-shot、冻结 LLM；CondAcc 用出现某示例时的条件平均准确率评分，Datamodels 用示例存在及位置拟合正确标签 logit margin。主实验 GPT-J-6B、OPT-13B；SST-2、BoolQ、Subj、SciCite、AGNews；报告平均/最低准确率、波动及代理误差。
- **重叠：** T2/T6 **高的方法类比**：§3.2、附录 A.3 用未见组合实测 Pearson 与 L1 误差；并非仅写线性公式。模型另按标签模式处理，不能解释成完全无条件、无位置依赖的主效应。T3 **部分**：§6.3 比较不同 LLM 的重要性相关与共享稳定示例，还评价跨模型共享 prompt；不是训练种子编辑迁移矩阵。T5 **部分**：随机抽样基线与最差表现。
- **证据/时间：** **全文**（§3、4、6.3、A.3–A.4）。早于本轮优先窗口，因 T2/T3 高度对应而保留；不称为新论文。

## 3. 已知工作的逐项更新核查

未读取前轮存档，无法判断存档具体保存到哪一版。下表的“无新版本”均指公开版本历史未显示 2026 年 6 月后进一步修订；不是声称站外不存在任何版本。没有更新证据的旧工作不另扩写贡献卡。

| 已知工作 | 版本与正文状态 | 本轮可确认的新增内容/限制 |
|---|---|---|
| [Beyond Accuracy / Right Results, Wrong Reasons](https://beyond-accuracy.github.io/) | 当前项目题名为 Beyond Accuracy；正文入口仍 Paper (soon)。 | 当前页面的专项核查见 C2；题名变化可见，页面内容新增日期不能确定。不把项目页当正文。 |
| [Super Agents and Confounders](https://arxiv.org/abs/2604.03463) | v1 2026-04-03 → v2 2026-10-22；两版 HTML 正文可读；IROS 2026 著录。 | 有新版本。核对 §V 和主表，插入/跨种子发现已见 v1；v2 为术语、表注等修改，不能据此宣称新增该实验。非逐字符全篇 diff。 |
| [Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction](https://arxiv.org/abs/2506.18291) | v1 2025-06-23，页面列 MIRU 2025；有公开 PDF/HTML 入口。 | 版本历史未显示后续版。本轮读摘要/版本页，不复述旧结果、不标为新增。 |
| [Zenodo 23266553：Model-aware neighbor selection…](https://zenodo.org/records/23266553) | 记录页及公开元数据端点均工具不可访问。 | **状态未知**；任务书所述 2027-10 禁运未独立复核。精确题名及缩短题名检索未定位可核实 arXiv/OpenReview 正文；未获得可验证作者名单，不能完成可靠的同作者扩展检索。 |
| [Zenodo 23261308：CauseGuard](https://zenodo.org/records/23261308) | 原记录与端点不可访问；找到[同名 23261309](https://zenodo.org/records/23261309)，v1，2026-10-09；作者字段 Peisen, Yang，资源类型 Software。 | 23261309 明示文件仍禁运至 2027-10-09，仅元数据可读；原记录与它的概念/版本关系未直接核实。精确名称限定 arXiv/OpenReview 无返回；作者名扩展未定位可核实正文。不引用描述中的性能数值。 |
| [You Mostly Walk Alone](https://arxiv.org/abs/2110.05304) | arXiv v1 2021-10-11；[作者公开 ICLR 2022 PDF](https://lmbweb.informatik.uni-freiburg.de/Publications/2022/MB22/paper-explainable-trajectory-prediction-iclr.pdf)可定位。 | 未发现 2026 新版；本轮做版本/链接核查，未重新精读全文。 |
| [CausalAgents](https://arxiv.org/abs/2207.03586) | v1 2022-07-07 → v2 2022-10-07；公开正文入口及[作者 PDF](https://khaledrefaat.com/causal-agents.pdf)。 | 未发现 2026 新版；引用追踪仍见其作为删除/因果标注基线。未作为本轮新增贡献。 |
| [Self-Supervised Relevance Modelling in Autonomous Driving via Counterfactual Analysis](https://arxiv.org/abs/2606.10688) | v1 2026-06-09 → v2 2026-06-17；[PDF 实际可读](https://arxiv.org/pdf/2606.10688)。 | 6 月有 v2，未见更晚修订。本轮读版本页、摘要及 PDF 首页，未逐版核对内容差异；不能声称 v2 新增某实验，也不能确认前轮是否已存 v2。 |
| [Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features](https://arxiv.org/abs/2511.00126) | v1 2025-10-31；有 PDF 入口。 | 无后续版证据；所选对象是预测模型，不是输入邻居，不能以其 oracle 结果充当 T4 输入选择兑现率。仅摘要/版本页。 |
| [RDAR: Reward-Driven Agent Relevance Estimation for Autonomous Driving](https://arxiv.org/abs/2509.19789) | v1 2025-09-24；有 PDF 入口。 | 未见 2026 新版/新公开正文事件；仅摘要/版本页，不重复存档贡献。 |
| [Identifying Driver Interactions via Conditional Behavior Prediction（CBP）](https://arxiv.org/abs/2104.09959) | v1 2021-04-20 → v2 2021-06-01；有 PDF 入口。 | 未见 2026 更新；仅摘要/版本页，不把条件行为建模自动等同于冻结输入集合 swap。 |

## 4. 检索范围、筛选与记录

### 4.1 范围与口径

使用公开 web 搜索及网页/PDF 阅读，无账户认证、key、token、邮箱参数或数据集下载。重点查询 2026 年 6 月后论文与已知工作的版本史；旧论文仅保留 T2/T3 高度相关的少数 T6 类比。搜索索引会返回第三方聚合页，但技术结论只取原论文、作者/项目页面及正式出版页。

访问/限定检索覆盖 arXiv、CVF Open Access、NeurIPS proceedings、PMLR（ICML/CoRL 等论文入口）、ACL Anthology、作者主页、项目页、Zenodo；另尝试 OpenAlex 和 Semantic Scholar 的公开接口。OpenReview 的页面访问受验证限制。IROS/ICRA 信息主要经 arXiv 著录、作者稿与已知工作引用链核查，并未宣称完整遍历各会议论文集。

引用追踪从 Super Agents 正文相关工作、CausalAgents、Selective Social-Interaction 的标题引用检索出发；反向追踪尝试 OpenAlex/Semantic Scholar 但不可访问，随后使用精确题名与作者页面搜索。没有取得完整被引列表，不能把这一过程称为完整引文网络检索。

停止口径：定向查询与最近候选核读后结束；**未记录或宣称每个主题达到连续 10 篇无新高/部分重叠**。查询返回数不是已读论文数，重复、聚合页、无关结果均包含在检索返回记录中。

### 4.2 主要未收录/未决候选

| 候选/入口 | 阅读程度 | 不列为新增高重叠证据的原因 |
|---|---|---|
| [Socialality Anchors: Towards Group-bounded Trajectory Prediction](https://arxiv.org/abs/2609.36852)（2026-09） | arXiv 摘要 | 分组轨迹预测模型；摘要不足以证实冻结预测器、截断外同场景候选单换。第三方关于附录扰动的说法未作证据。 |
| [EdgeVTP](https://openaccess.thecvf.com/content/CVPR2026W/EVW/html/Kim_EdgeVTP_Exploration_of_Latency-efficient_Trajectory_Prediction_for_Edge-based_Embedded_Vision_CVPRW_2026_paper.html)（CVPRW 2026） | 正式出版摘要 | 邻居数量/延迟预算相关，但未核实对象级 swap 效应分解或跨模型修改迁移。 |
| [Shapley Context Pruning](https://arxiv.org/abs/2607.16209) | arXiv 摘要 | 属上下文剪枝；所见元数据日期与编号月份存在不一致，未判定新版本时间。未核实单换残差或迁移实验，未扩充 T6 篇数。 |
| KnowMTP（CVPR 2026 线索） | 会议日程/搜索线索 | 未定位可验证技术正文；不能由题名或二手综述判断 T1/T2。限定 arXiv、OpenReview、CVF 的精确名称查询无返回。 |
| ASPILin、Snapshot、FJMP | 摘要/检索筛选 | 对象选择、风险排序或交互图相关，未形成所需冻结单换/分解的高重叠证据；较早且不满足本轮收录阈值。 |
| AdvDO、RobustTraj 等轨迹攻击/稳健性结果 | 检索/摘要筛选 | 主要为历史轨迹扰动，不据攻击“迁移”字样推断输入集合成员编辑迁移。 |
| ForecastLite 模型路由线索 | 作者公开项目检索 | 模型选择与输入对象选择不同，未充当 T4 的直接证据。 |

这些是本轮筛选理由，未读正文的候选不能据此断言其全文绝无相关实验。

### 4.3 访问失败、验证与执行偏差

| 事件 | 观察及处理 |
|---|---|
| Beyond Accuracy 首次直开失败 | 工具返回 Internal Error；之后经实验室公开链接成功读取项目页。最终状态为可读项目页，不能继续写成网站被封锁。 |
| OpenAlex、Semantic Scholar 公开接口 | 返回“not accessible via this tool”；未取得引用数据。不能把工具错误归因成服务明确拒绝或必须付费。 |
| OpenReview forum | 跳转 browser verification，要求完成验证。停止该访问；未登录、未解验证、未绕过。 |
| Zenodo 23266553、23261308 | 页面及常规公开元数据端点不可访问；23261309 页面可读，禁运文件未访问。 |
| 本地无认证 arXiv 读取尝试 | 一次 DNS/getaddrinfo 失败；随后使用公开网页工具。未安装包、未连接实验服务器。 |
| **目录边界执行偏差** | 在读到任务书的禁止条款前，为定位任务书/AGENTS，曾在 task-5 根目录执行文件查找及目录列举，因而看到了兄弟目录名称/文件路径元数据；这违反了“不得列目录或搜索”边界。没有打开其他执行方或旧综述的研究内容。发现约束后停止根目录枚举，所有后续项目文件访问与产出均限定本任务目录。不能把本次执行表述为完全满足了目录独立性要求。 |

### 4.4 可复核查询日志

下表时间均为 **2026-11-14，Asia/Taipei（UTC+08:00）**，记录工具返回时刻。S 为搜索，O 为打开/定位；混合批次可包含两者。计数格式为“返回搜索记录 / 全部来源块”，不是引擎总命中数，也不是独立论文数。批量查询共用返回池，无法可靠把每条结果分配给单一查询，因此不编造逐查询命中数。

完整请求、域名限制、返回标题/URL、来源句柄、访问状态见同目录 [SEARCH_LOG_CL188A.json](D:/Codex/2026-10-23/task-5/cl188a_lit_round3_codex/SEARCH_LOG_CL188A.json)。日志只保留检索元数据，不复制论文全文。总计 **35 次工具批次、55 个查询、327 条返回搜索记录**（含重复与无关结果）。

| 批次 | 时间 | 查询 / 阅读目标 | 记录数 | 失败或验证 |
|---|---|---|---|---|
| S01 | 16:28:49 | "Beyond Accuracy" "Right Results" trajectory<br>"Super Agents and Confounders"<br>"trajectory prediction" "agent selection" 2026<br>"motion forecasting" "neighbor selection" 2026 | 20 / 20 | — |
| O01 | 16:28:59 | open: https://beyond-accuracy.github.io/<br>open: https://arxiv.org/abs/2604.03463<br>open: https://arxiv.org/abs/2506.18291<br>open: https://zenodo.org/records/23266553<br>open: https://zenodo.org/records/23261308 | 0 / 5 | tool_access_error: https://beyond-accuracy.github.io/<br>tool_access_error: https://zenodo.org/records/23266553<br>tool_access_error: https://zenodo.org/records/23261308 |
| O02 | 16:29:07 | open: https://arxiv.org/html/2604.03463v2<br>open: https://arxiv.org/html/2604.03463v1<br>open: https://arxiv.org/abs/2606.10688<br>open: https://arxiv.org/abs/2511.00126<br>open: https://arxiv.org/abs/2509.19789 | 0 / 5 | — |
| S02 | 16:29:15 | site:beyond-accuracy.github.io<br>"Right Results, Wrong Reasons" trajectory<br>"Model-aware neighbor selection" <br>"CauseGuard" trajectory | 18 / 18 | — |
| S03O03 | 16:29:27 | "23266553"<br>"Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation"<br>"Auditing Behavioral Reliance" arxiv OpenReview<br>open: https://arxiv.org/abs/2110.05304<br>open: https://arxiv.org/abs/2207.03586<br>open: https://arxiv.org/abs/2104.09959<br>open: https://ircv.hanyang.ac.kr/publications/ | 14 / 18 | — |
| O04 | 16:29:35 | open: https://arxiv.org/html/2604.03463v2 @55<br>open: https://arxiv.org/html/2604.03463v1 @55<br>open: https://ircv.hanyang.ac.kr/publications/ @10<br>open: https://zenodo.org/records/23261309 | 0 / 4 | — |
| S04O05 | 16:29:47 | "trajectory prediction" "agent" "insertion" 2026<br>"trajectory prediction" "Shapley" "interaction" 2026<br>"motion forecasting" "oracle" "selection" 2026<br>open: https://arxiv.org/html/2604.03463v2 @90<br>open: https://arxiv.org/html/2604.03463v2 @150<br>open: https://arxiv.org/html/2604.03463v2 @210<br>open: https://arxiv.org/html/2604.03463v2 @265<br>click: https://ircv.hanyang.ac.kr/publications/ link#9 | 16 / 21 | — |
| O06 | 16:29:53 | open: https://beyond-accuracy.github.io/ @0<br>open: https://arxiv.org/html/2604.03463v2 @92 | 0 / 2 | — |
| O07 | 16:30:00 | open: https://arxiv.org/html/2604.03463v2 @186<br>open: https://arxiv.org/html/2604.03463v1 @187 | 0 / 2 | — |
| S05 | 16:30:07 | "trajectory prediction" "agent removal" 2026<br>"trajectory prediction" "agent" "replacement" frozen<br>"motion forecasting" "interaction" "Shapley" 2026 -site:emergentmind.com -site:alphaxiv.org<br>"in-context" "datamodels" selection | 19 / 19 | — |
| S06 | 16:30:19 | "context" "Shapley" "interaction" 2026 retrieval<br>"demonstration selection" "transfer" "2026"<br>"trajectory prediction" "neighbor" "oracle"<br>"motion forecasting" "agent-removal" | 20 / 20 | — |
| S07 | 16:30:32 | trajectory prediction neighbor selection counterfactual oracle frozen 2026<br>"trajectory prediction" "agent selection" "2026" after:2026-06-01 before:2026-11-15<br>"motion forecasting" "random seeds" "importance"<br>"trajectory" "swap" "agents" prediction context | 25 / 25 | — |
| O08 | 16:30:52 | open: https://arxiv.org/abs/2607.16209<br>open: https://arxiv.org/abs/2609.36852<br>open: https://arxiv.org/abs/2302.11042<br>open: https://aclanthology.org/2026.findings-acl.505.pdf | 0 / 4 | — |
| S08O09 | 16:31:04 | "Super Agents and Confounders" -site:emergentmind.com -site:arxiv.org -site:alphaxiv.org<br>"CausalAgents" 2026 motion forecasting<br>"Selective Social-Interaction" 2026<br>open: https://api.openalex.org/works?search=Super%20Agents%20and%20Confounders&per-page=5<br>open: https://api.semanticscholar.org/graph/v1/paper/ARXIV:2604.03463?fields=title,year,citations.title,citations.url,references.title | 19 / 21 | tool_access_error: https://api.openalex.org/works?per-page=5&search=Super+Agents+and+Confounders<br>tool_access_error: https://api.semanticscholar.org/graph/v1/paper/ARXIV%3A2604.03463?fields=title%2Cyear%2Ccitations.title%2Ccitations.url%2Creferences.title |
| O10 | 16:31:20 | open: https://arxiv.org/html/2302.11042v2<br>open: https://openreview.net/forum?id=7RyvWhdiqp<br>find: https://aclanthology.org/2026.findings-acl.505.pdf :: transfer<br>find: https://aclanthology.org/2026.findings-acl.505.pdf :: swap<br>find: https://aclanthology.org/2026.findings-acl.505.pdf :: pairwise<br>find: https://aclanthology.org/2026.findings-acl.505.pdf :: oracle | 0 / 6 | browser_verification: https://openreview.net/forum?id=7RyvWhdiqp |
| S09 | 16:31:32 | site:arxiv.org "motion forecasting" "selection" "2026"<br>site:openaccess.thecvf.com "trajectory" "neighbor" "2026"<br>site:proceedings.neurips.cc "agent" "removal" "forecasting"<br>site:proceedings.mlr.press "trajectory" "selection" "2026" | 14 / 14 | — |
| S10 | 16:31:42 | "KnowMTP" "arxiv"<br>"KnowMTP" site:openaccess.thecvf.com<br>"agent selection" trajectory oracle -LLM -language<br>"neighbor selection" "prediction" "2026" vehicle | 22 / 22 | — |
| S11 | 16:31:52 | "KnowMTP"<br>"trajectory prediction" "agent selection" -LLM -language -tool<br>"trajectory prediction" "insertion" -LSTM -survey -path -maritime<br>"motion forecasting" "oracle" "context" | 18 / 18 | — |
| O11 | 16:32:06 | open: https://arxiv.org/html/2302.11042v2 @75<br>open: https://arxiv.org/html/2302.11042v2 @230<br>open: https://arxiv.org/html/2302.11042v2 @570<br>open: https://arxiv.org/html/2212.10378 | 0 / 4 | — |
| O12 | 16:32:18 | open: https://zenodo.org/api/records/23266553<br>open: https://zenodo.org/api/records/23261308<br>find: https://arxiv.org/html/2302.11042v2 :: 4.2 Do<br>find: https://arxiv.org/html/2302.11042v2 :: 8.1 Can<br>find: https://arxiv.org/html/2212.10378 :: 6.3 Do<br>find: https://arxiv.org/html/2212.10378 :: A.3 Evaluating | 0 / 6 | tool_access_error: https://zenodo.org/api/records/23266553<br>tool_access_error: https://zenodo.org/api/records/23261308 |
| S12 | 16:32:26 | "CauseGuard" site:arxiv.org<br>"CauseGuard" site:openreview.net<br>"Peisen" "neighbor" forecasting<br>"sensitivity distillation" "forecasting" | 19 / 19 | — |
| S13-1 | 16:32:38 | "Model-aware neighbor selection" [domains: arxiv.org, openreview.net, zenodo.org] | 0 / 0 | — |
| S13-2 | 16:32:38 | "CauseGuard" [domains: arxiv.org, openreview.net] | 0 / 0 | — |
| S13-3 | 16:32:38 | "Beyond Accuracy" "Motion Forecasting" [domains: arxiv.org, openreview.net, neurips.cc] | 6 / 6 | — |
| S13-4 | 16:32:38 | "KnowMTP" [domains: openaccess.thecvf.com, openreview.net, arxiv.org] | 0 / 0 | — |
| S14-1 | 16:32:52 | trajectory prediction adversarial agent insertion removal | 23 / 23 | — |
| S14-2 | 16:32:52 | motion prediction "agent" "additive" | 22 / 22 | — |
| S14-3 | 16:32:52 | trajectory forecasting "neighbor selection" oracle | 22 / 22 | — |
| S14-4 | 16:32:52 | "trajectory prediction" "agent selection" "frozen" | 12 / 12 | — |
| O13 | 16:33:21 | open: https://arxiv.org/html/2604.03463v2 @233<br>open: https://arxiv.org/html/2604.03463v1 @234<br>open: https://arxiv.org/html/2302.11042v2 @100<br>open: https://arxiv.org/html/2302.11042v2 @264 | 0 / 4 | — |
| O14 | 16:33:34 | open: https://aclanthology.org/2026.findings-acl.505.pdf @145<br>open: https://aclanthology.org/2026.findings-acl.505.pdf @224<br>open: https://aclanthology.org/2026.findings-acl.505.pdf @410<br>open: https://aclanthology.org/2026.findings-acl.505.pdf @520 | 0 / 4 | — |
| O15S15 | 16:36:56 | "In-context Example Selection with Influences" venue Nguyen Wong<br>"Data Curation Alone Can Stabilize In-context Learning" ACL 2023<br>open: https://arxiv.org/html/2212.10378 @145<br>open: https://arxiv.org/html/2302.11042v2 @100<br>open: https://arxiv.org/html/2604.03463v2 @276 | 18 / 21 | — |
| O16 | 16:37:04 | open: https://arxiv.org/abs/2302.11042<br>open: https://arxiv.org/abs/2601.03378<br>open: https://arxiv.org/abs/2606.10688<br>open: https://arxiv.org/pdf/2606.10688 | 0 / 4 | — |
| O17 | 16:37:16 | find: https://arxiv.org/html/2212.10378 :: 3.2<br>find: https://arxiv.org/html/2212.10378 :: A.3<br>find: https://arxiv.org/html/2302.11042v2 :: 3.1<br>find: https://arxiv.org/html/2302.11042v2 :: 8.1 | 0 / 4 | — |
| O18 | 16:38:36 | open: https://aclanthology.org/2026.findings-acl.505/ | 0 / 1 | — |

日志备注：查询零返回仅代表当次限定检索结果，不代表论文不存在。来源块可能包括查找无匹配、工具错误或重复读取；题名筛选未决者不计入高重叠发现。

