# CL112 v2：相关工作与研究缺口审计（只读文献，不写方法）

本文件替代 v1（SHA-256 `e4d3c106b4cb3b1aeb93f5ba08cdc8d562250e88fb05d6e18caed82db950d46c`）。v1 把所有平台都当作必需，Google Scholar、IEEE、ACM 一拒绝访问就整体停止。v2 只改访问规则，以及与之相关的检索、全文获取和记录条款；研究设定、C1–C6 和产出要求不变。

## 0. 你的任务和交付标准
目标只有一个：**找出有没有人已经做过我们打算做的事，以及做到了哪一步。** 我们要发论文，漏掉一篇已经做过同样事情的工作，后面几周的实验就白做了。所以你的价值在于**查全、查准、读原文**，而不是写一篇流畅的综述。

工作目录：`D:\Codex\2026-10-23\task-5\cl112_lit_review\`。所有产出放在这里，其他目录一律不碰。不连实验服务器。

**0.1 开工前先做访问探测。** 结果写在 `SEARCH_LOG.md` 开头，每项写端点、时间、HTTP 状态或工具返回、是否可用。
- **必需 A：arXiv。** 摘要页和全文（HTML 或 PDF）都要能打开，例如 `https://arxiv.org/abs/2207.03586` 和 `https://arxiv.org/pdf/2207.03586`。arXiv 检索 API 也要能用，例如 `http://export.arxiv.org/api/query?search_query=all:%22agent%20selection%22%20AND%20all:trajectory&max_results=50`。
- **必需 B：至少一个公开 API，同时能做「关键词检索」和「查引用、查参考文献」：**
  - Semantic Scholar Graph API：
    - 检索 `https://api.semanticscholar.org/graph/v1/paper/search?query=<词>&fields=title,year,externalIds,venue,abstract&limit=100`
    - 前向引用 `https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000`
    - 后向参考文献：把上面的 `citations` 换成 `references`
  - OpenAlex API：
    - 检索 `https://api.openalex.org/works?search=<词>`
    - 前向引用 `https://api.openalex.org/works?filter=cites:<OpenAlex 作品 ID>`
    - 后向参考文献：单篇记录的 `referenced_works` 字段

  这些 URL 格式是审查方凭记忆给的。如果报格式错误，可以查官方文档（api.semanticscholar.org/api-docs、docs.openalex.org）自行调整。
- **可选（不可用就记录，然后继续）：** 通用网页搜索工具、Semantic Scholar 网页、Google Scholar、OpenReview、CVF、IEEE Xplore、ACM DL、作者主页。

**0.2 停止条件只有两条：** 必需 A 不可用；或者必需 B 的两个 API 都不能完成「检索 + 查引用」。其他平台被拒都不停。任何情况下都不得凭记忆写文献。

**0.3 访问方式限制：**
- 只用无需登录的公开访问。不得使用 API key、token、浏览器 cookie 或任何已登录状态；请求里不要加邮箱参数（例如 OpenAlex 的 `mailto`）。
- 可以用联网工具，也可以用 curl 或 Python 标准库发只读 GET 请求，但不安装任何包。
- 如果要写脚本，只放在 `cl112_lit_review\tools\`，每个用途一个文件，不写测试。API 的原始返回可以存到 `cl112_lit_review\raw\`。
- 遇到限流（HTTP 429）就退避重试，同一请求最多 5 次。仍然失败就换另一个 API，并在日志里记录。
- 不得绕过付费墙或反爬限制：不用镜像站、影子图书馆或网页缓存。

## 1. 我们的研究（只用于判断重叠，不要评价它好不好）
- **设定**：轨迹预测模型（UniTraj 的 AutoBot，之后 Wayformer）对每个目标只接收 K 个周边 agent（AutoBot 除目标外 K=14），原生做法按距离截断。场景里候选 agent 数 N 常大于 K。模型训练完后**冻结**，K 固定，不改模型。
- **动作**：每个窗口最多执行一次：
  - 删除 D(o)：从原生 K 个里去掉 o，保持其余顺序，压紧，尾部补空；
  - 替换 R(o,i)：先删 o，再把截断外的同场景候选 i 放进最后一个占用槽；
  - 或者弃权。合法动作数为 K×(N−K) 加 K 个删除。
- **度量**：
  - 损失 J 为 ego 的 Top-1 ADE（前 3 秒）；动作收益 D(a)=J(S0)−J(a)；
  - 事后上限 oracle headroom H=max(0, max_a D(a))，需要穷举全部合法动作，要用未来真值。
- **策略**：只用决策时可得的历史信息，候选为随机替换的精确期望、常速度最近接近距离启发式、直接回归收益的学习选择器、学习删除策略。在 dev（40 个 vehicle-day）上拟合锁定，在封存的 confirmation（243 个 vehicle-day）上只评估一次，日等权，考虑同车同日相依。
- **我们打算主张的贡献，逐条编号，后面都要拿来对照**：
  - **C1** 在大规模真实数据（全量 nuPlan）和公开架构上，量出固定 K 下「换哪些 agent 输入」的事后上限有多大，上限通过穷举单次删除/替换得到。
  - **C2** 预先登记、只用历史信息的选择策略，在留出、封存的数据上**前瞻地**兑现了多少上限，并在同一批窗口、同一动作集、同一加权下和上限对比。
  - **C3** 把替换拆成「删除」和「补入」：
    - 补入相对空槽的增量 F；
    - 在同一个被删对象下，「选择补入谁」相对「从同场景截断外候选中均匀随机补入」的超额 F_excess。
  - **C4** 把学习删除策略当作真正的竞争策略：删除相对不动作的净收益，以及「选择删谁」相对随机删除的优势。
  - **C5**（次要、描述性）日级的 headroom 与策略收益之间的排序关联，以及最坏可得损失 L 与 H 的关系，用来检查上限是否只反映「模型对任意替换都敏感」。
  - **C6**（方法学定位，不是主贡献）预登记、封存确认集，以及按 vehicle-day 处理相依的评估纪律。

## 2. 已知的相关工作（起点，不是全部）
以下我们已经知道，**每一篇都要读原文复核**，不能照抄这里的描述：
- CausalAgents（arXiv 2207.03586）
- You Mostly Walk Alone（ICLR 2022；重点看 Appendix B 的随机替换邻居实验）
- Identifying Driver Interactions via Conditional Behavior Prediction（CBP，arXiv 2104.09959；重点看 §V-E、§V-F）
- Super Agents and Confounders（arXiv 2604.03463）
- Selective Social-Interaction via Individual Importance（arXiv 2506.18291）
- Snapshot（arXiv 2409.01971）
- ASPILin（arXiv 2405.13152）
- Co-MTP（arXiv 2502.16589）
- HOIST（arXiv 2312.02467）
- Curb Your Attention、CaDeT、IMPACT（RA-L）、ProxySPEX、SIMMF、V2X-RECT、Load-Aware Agent Selection、RDAR、Dynamic Model Selection（ORR）
- 一篇题目以「Rethinking」开头的 ECCV 2026 论文：我们的记录说它提出过 C2 的宽泛版本，**请找出它的确切题目**；找不到就写「未找到」。

## 3. 检索协议（必须逐项执行，并记录在日志里）
**3.1 分面检索。** 下面每个分面至少用 4 组查询词。每组都在 arXiv 检索 API 上跑一次，再在一个可用的 API 上跑一次（Semantic Scholar 优先，不可用就用 OpenAlex）；有网页搜索工具时再加一次网页搜索。记录查询词、来源、日期、命中数和前 30 条结果中相关的条目：
- F1 轨迹/运动预测中的 agent 选择、邻居选择、上下文选择（agent selection, neighbor selection, context selection, relevant agents, interaction relevance）
- F2 输入扰动与反事实：删除或替换 agent 对预测的影响（agent removal, counterfactual, perturbation, robustness to irrelevant agents, causal agents）
- F3 预测里的 agent 重要度与归因（Shapley, feature attribution, importance estimation, influence）
- F4 效率导向的 token/agent 剪枝与预算（token pruning, agent pruning, budget, efficient motion forecasting, sparse attention）
- F5 协同感知/通信中的「选哪些 agent」（Who2com、When2com、Where2comm 及后续，collaborator selection under bandwidth budget），以及 V2X 场景下选择性传输
- F6 规划导向的相关性（planning-aware agent relevance, which agents matter for planning, risk-aware selection）
- F7 「oracle 上限 vs 可部署策略」的评估范式，包括其他领域的子集或特征选择 oracle 与学到的选择器差距（oracle gap, realizable gain, prospective evaluation）

**3.2 滚雪球。** 用 0.1 中可用的 API，对第 2 节全部论文和第 4 节判为「高度重叠」的每篇论文，查后向参考文献和前向引用，前向重点看 2024–2026，并记录新增条目。引用超过 1000 条的，先按年份筛出 2023–2026，再逐条看题目，需要时看摘要。

**3.3 停止条件。** 连续两轮滚雪球都没有新增「部分重叠」及以上的论文，才能停。时间截止到 2026-11。

**3.4 不许做的事。**
- 没有可点开的 URL 或 arXiv 号的论文，不得列入；
- 不得凭摘要判断「高度重叠」；
- 不得推断会议或期刊：正式出版信息只认 API 的 venue 字段或出版方页面，看不到就写「arXiv 预印本」；
- 引文每段不超过两句，并注明节号或页码。

## 4. 阅读深度
- **A 级（必须读全文，包括方法、实验和附录）**：第 2 节全部论文，以及检索中对任何一条 C 可能达到「部分重叠」及以上的论文。数量预计 15–30 篇；超过 40 篇就停下报告，不要缩减阅读深度。
- **B 级（读摘要和实验设定即可）**：其余相关论文，标注「仅读摘要」。
- **全文获取顺序**：arXiv → OpenReview → CVF open access → Semantic Scholar 的 `openAccessPdf` 字段或 OpenAlex 的 `open_access.oa_url` → 作者主页。
- **都拿不到全文时**：
  - 写进 `UNVERIFIED.md`，最高只能判「部分重叠（未读全文）」；
  - 如果摘要或图表说明显示它可能对某条 C 达到「高度重叠」，**必须**同时写进 `RED_FLAGS.md`，标「疑似，未读全文」，由我们手动取全文后再判。

## 5. 每篇论文要填的卡片（`PAPER_CARDS.md`，A 级必须全部填）
- 题目、作者、年份、出处（正式出版或 arXiv）、链接
- 任务：车辆还是行人，单目标还是联合预测；数据集；所用模型
- 输入预算：有没有固定 K；选择发生在训练时还是推理时；模型是否冻结
- 动作：删除、替换、重排、软加权还是剪枝；候选是否来自原生截断之外；替换来源是同场景还是其他场景
- 有没有「oracle 或事后最优」的度量；是否穷举
- 有没有只用历史或决策时信息的可部署选择策略；它在留出数据上和 oracle 怎么比
- 有没有把收益拆成删除与补入，或者拿随机删除、随机补入做对照
- 统计与评估：是否预登记；有没有留出确认集；怎样处理相依和多重比较
- 主要结论，附 1–2 段原文引文和节号或页码
- **与 C1–C6 的逐条关系**：每条给一个等级，并写一句依据。等级为：完全相同 / 高度重叠 / 部分重叠 / 相邻 / 无关

## 6. 产出文件
1. `SEARCH_LOG.md`：开头是 0.1 的访问探测表；之后是每次查询的分面、查询词、来源、日期、命中数、选中条目；以及滚雪球每一轮的新增条目。
2. `PAPER_CARDS.md`：如第 5 节。
3. `CLAIM_OVERLAP_MATRIX.md`：行是 A 级论文，列是 C1–C6，格子写等级和一句依据（附节号）。表后对每条 C 写一段：
   - 与它最接近的 3 篇是哪几篇；
   - 它们已经做到哪一步；
   - 我们这条还剩下什么是没人做过的，必须具体到设定、度量或对照的差别；
   - 安全措辞：可以怎么说，不能怎么说。
4. `RED_FLAGS.md`：任何对某条 C 达到「完全相同」或「高度重叠」的论文，单独列出，写清楚哪一部分已经被做掉，给出原文证据；第 4 节的「疑似，未读全文」也列在这里。**这是最重要的产出，宁可多报。**
5. `GAPS_AND_ENTRY_POINTS.md`：只基于文献证据，列出最多 5 个目前文献明确没有覆盖、且与我们的设定直接相关的缺口。每个缺口写：
   - 证据：哪些论文接近但没做到，差在哪里；
   - 它与 C1–C6 中哪条对应；
   - 风险：最可能被审稿人指出的已有工作。

   不要提新方法，不要写实验方案。
6. `UNVERIFIED.md`：没能读到全文（包括付费墙）、链接失效或只读了摘要的论文，各自说明原因和尝试过的来源。
7. `REPORT_CL112.md`：说明做了什么、读了多少篇（A 级多少、B 级多少）、各分面检索了多少条、哪些平台不可用，以及你自己最不确定的三处判断。

## 7. 交回时给我
- 七个文件的路径和 SHA-256；
- 访问探测表全文；
- `RED_FLAGS.md` 全文；
- `CLAIM_OVERLAP_MATRIX.md` 表后的六段逐条结论全文；
- A 级论文清单（题目、年份、链接）。

报告用中文，引文保留原文英文。
