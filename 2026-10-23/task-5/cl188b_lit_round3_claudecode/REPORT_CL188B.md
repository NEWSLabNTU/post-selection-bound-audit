# REPORT_CL188B：第三轮定向文献检索（Claude Code 执行）

- 执行：Claude Code（Opus 5.5），2026-11-14 16:35–16:56（本机时间，UTC+8），单会话，未用多代理工作流。
- 依据：`PROMPT_CL188B_lit_round3_claudecode.md`。
- **提示词 SHA 不符，需审查方核对**：用户给出 `e7669876…5d4f`；本地文件实测 SHA-256 为 `e766987e8c7e843bb46a2450ba49924df3b9b8e28c9960f042c2e85d5e373830`（UTF-8、LF、无 BOM，修改时间 2026-11-14 16:23:01 +0800；换成 CRLF 也对不上）。两者只有前 7 位一致。文件内容与 CL188B 的描述一致，执行方按此文件执行。
- **边界自报**：读到 §0 之前，为了定位提示词，执行方在 `D:\Codex` 下按文件名 `PROMPT_CL188B*` 递归搜索过一次。这次搜索遍历了 `task-5` 的子目录，只返回了本提示词一个路径，没有显示其他文件名，也没有读取任何内容。此后再没有访问本目录以外的 `task-5` 内容。
- 访问方式：`curl`/Python `urllib`，不带 cookie、登录态、API key 或邮箱参数（OpenAlex 请求不带 `mailto`），通用 UA；外加内置 WebSearch。没有安装任何包。PDF 只下载了论文本身（arXiv/NeurIPS 幻灯片），放在会话临时目录，不在本目录。

---

## 1. 一页结论

只列出**高重叠**与**部分重叠**的工作。"高"指同一问题、同一设定或几乎同一做法；"部分"指做了其中一环，或者在别的领域做了同构的事。理由详见第 2、3 节。

| 主题 | 重叠 | 工作（一行） |
|---|---|---|
| **T1 补入/替换** | 高（存档内，无更新） | Zenodo 23266553 "Model-aware neighbor selection…LOO sensitivity distillation"：冻结预测器上按 LOO 敏感度在共同候选池里选 K 个邻居，并做了穷举子集分析。仍是 v1，禁运到 2027-10-09，未见同名论文公开。 |
| T1 | 部分（新） | CADET（arXiv 2606.14438，v4）：冻结的 E2E 规划器 SparseDrive 上做单个 agent query 删除，另有一个"插入一个无关物体"的探针（CSI-ins）。插入的是合成的无关物体，不是同场景里被截断的对象；度量是规划变化量，不是真值损失。 |
| T1 | 部分（存档内，有新材料） | Beyond Accuracy / Right Results, Wrong Reasons（NeurIPS 2026 E&D）：只做删除（LOO 加组删除）；"dummy injection"只用作稳定性扰动。公开代码只实现了删除，没有补入或替换。 |
| T2 可分解性 | 部分（新，非驾驶） | CASI（2610.20293）：检索动作集合上，用穷举回放检验联盟依赖性。证明 m≥4 时单个、LOO、全集三个端点一般不能确定 Shapley 分配，只有集合价值是加性时才能确定。 |
| T2 | 部分（新，非驾驶） | Cross-Component Interference（2605.05716）：对 5 个组件做 2^5 全因子实验，比较主效应回归和成对交互模型，计算 Shapley 和 Harsanyi 三阶交互，统计次模性违反。 |
| T2 | 部分（新，非驾驶） | CUE-R（2604.05467）：两条支持证据的双删实验显示非加性（联合删除的下降大于任一单删）。只有双删，没有"删一个＋加一个"的分解。 |
| **T3 跨种子/跨模型** | 部分（存档内，有新材料） | Beyond Accuracy：5 个架构之间 LOO 排名的平均 Spearman ρ 约 0.02（AV2 0.026，Waymo 0.021）；项目页新写明"每个架构再训 2 个种子（15 个 Waymo checkpoint）"，复现了接近零的一致性。 |
| T3 | 部分（存档内，v2 无新实验） | Super Agents and Confounders（2604.03463v2，IROS 2026 定稿）：5 个训练种子在"哪些 agent 有益"上的一致性接近随机基线。v2 相对 v1 是编辑性修改。 |
| T3 | 部分（新，非驾驶类比） | Repairs for Whom?（2610.38610）：在失败轨迹上选"替换哪一步、换成什么"。用另一个模型的 rollout 选出的替换，放到实际执行的模型上会损失价值，两个模型在分歧样本上偏好相反的替换。 |
| T4 事后最优 vs 可部署 | 高（存档内，无更新） | Zenodo 23266553（同上）：同时给出离线 LOO 教师和只用部署时信息的学生，并做穷举子集分析。仍在禁运。 |
| T4 | 部分（新，非驾驶类比） | Receiver-Specific Interventional Valuation（2610.21504）：只用发送端可得信息估计每个单元的 LOO 价值，与参考 LOO 比较（符号恢复 68.4%，Spearman 0.302），并比较预算受限选择与穷举子集。 |
| T4 | 部分（新，非驾驶类比） | Repairs for Whom?：以"部署 agent 自己的 rollout 选择"为参照，度量其他评估器（贪心回放、更强模型、环境 oracle、裁判）损失的部署价值。 |
| **T5 对称性/零参照** | 部分（新） | CADET：指出"用审计分数自己挑删除目标"的稳定性探针是退化的，因此改用与审计分数解耦的真值删除探针和插入探针。 |
| T5 | 部分（新） | Beyond the Leaderboard（2609.22582）：除了删除行人，还加了一个"无关的光照变化"对照，用来量"不需要反应时规划会不会动"。只读了摘要。 |
| T5 | 部分（存档内，有新材料） | Beyond Accuracy：Faithfulness 检验比较 top-5、随机 5 个、bottom-5 的组删除（严格排序比例 67%/63%，随机机会 1/6）；稳定性检验做了噪声、dropout、dummy 注入。 |
| **T6 同构问题** | 部分（新） | CUE-R（REMOVE/REPLACE/DUPLICATE 单条检索证据；Qwen-3 8B 与 GPT-5.2）；RepoShapley（2601.03378，冻结生成器上做代码块 Shapley 保留/丢弃，surrogate game 显式建模交互）；CASI；Cross-Component Interference；Receiver-Specific Valuation；Repairs for Whom?。 |

**没找到的（仅限已查范围，见第 4 节）**：
- 在冻结的轨迹预测器上，把输入里的一个对象换成同场景中被距离或数量上限截断在外的对象，并用真值误差度量收益：除存档内的 Zenodo 23266553（禁运，只能看到描述）外，arXiv（API 与网页检索）、OpenAlex、WebSearch、NeurIPS/CVF 公开页里都没有找到。
- 把"删一个＋加一个"的效应写成两部分之和并检验：驾驶领域没有找到。非驾驶领域只有上表 T2 中的近似工作。
- 把一个模型上选出的对象修改搬到另一个模型、度量剩余效果：驾驶领域没有找到。现有工作只比排名一致性（Beyond Accuracy、Super Agents）。

---

## 2. 论文卡片

（本轮新收录的论文。存档内已知工作的更新见第 3 节。只读摘要的论文不引关键数字。）

### 2.1 CADET — Physics-Grounded Causal Auditing of End-to-End Driving Planners
- 作者：Zikun Guo, Minglan Chen, Jinyou Zhai, Rongjin Zou。arXiv 2606.14438（v1 2026-06-12，现为 v4）。https://arxiv.org/abs/2606.14438
- 做了什么：在冻结的 E2E 规划器上做训练无关的审计。以单个 query（agent 或地图元素）的删除算子（替换成均值 query 或空 token）定义规划对该 query 的依赖（§III-B/C），再融合物理几何先验（TTC、可行驶走廊、类别），找出"模型依赖但物理上不可能影响决策"的 query（PCR，§IV-A）。基准里有三类扰动（§IV-B）：spurious（CSI）、causal-link（CRI）、distribution-shift（CCS，比如昼夜）。测试时屏蔽被标记的 query（TCM，§IV-C）。数据：合成的 SpurGen（400 个场景，Table I；结果取 5 个随机种子的平均，§VI-A），以及 nuScenes-mini 验证集 81 个关键帧上的预训练 SparseDrive（stage-2，ResNet-50；只重跑规划头，§V-B）。
- 重叠：
  - **T1 部分**：有单对象删除，也有"插入一个对象"的探针。CSI-ins 在走廊外随机横向偏移处插入一个无关物体，比较插入前后的规划（§IV-B 式 10）。但插入的是合成物体，不是同场景中被截断的候选；度量是规划距离，不是用真值算的 ADE 收益；对象不受 K 上限截断。
  - **T5 部分**：明确指出"按审计分数自己挑删除目标"的稳定性探针是退化的：以该分数屏蔽的模块在这个探针上必然得满分（Table III）。因此改用与分数解耦的真值删除探针 CSI-gt 和插入探针 CSI-ins（§IV-B）。文中还报告，屏蔽物理无关 agent 后，官方开环 L2 只有很小变化，作者据此认为 L2 测不出因果依赖（摘要、§VI-E）。具体数值在 HTML 版里是公式渲染，没能抽取，所以不引。
  - T3、T4：无。
- 阅读：**全文**（arXiv HTML，§I–VI-A 与 §V-B）。

### 2.2 Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift
- 作者：Ruolin Yang, Zilin Huang, Buoyue Wang 等。arXiv 2609.22582（2026-09-18）。https://arxiv.org/abs/2609.22582
- 做了什么：对 6 个已发布的 E2E/VLA 策略，在几百个真实帧上各做两种编辑：删掉行人，或换成夜间光照。用独立检测器核验编辑是否生效，把规划轨迹的变化当作诊断，定义五项检查，其中包括"在不需要反应时规划是否移动"和"无关光照变化让规划移动了多少"。还做了一次预注册的左舵到右舵迁移检验。
- 重叠：
  - **T5 部分**：用"无关扰动"作对照，区分有意义的反应和一般性的输入敏感。
  - T1 低：只删一个行人，不补入不替换，度量不是真值损失。
  - T3 低：做的是跨站点迁移，不是跨种子或跨模型。
- 阅读：**只读摘要**（OpenAlex/arXiv 元数据）。

### 2.3 CUE-R: Beyond the Final Answer in Retrieval-Augmented Generation
- 作者：Siddharth Jain, Venkat Narayan Vedam。arXiv 2604.05467（2026-04-07）。https://arxiv.org/abs/2604.05467
- 做了什么：对单条检索证据施加 REMOVE、REPLACE、DUPLICATE 三种算子，度量正确性、基于代理的 grounding、置信误差和轨迹散度。数据是 HotpotQA（distractor 设置）和 2WikiMultihopQA；模型是 Qwen-3 8B（主分析 200 例）和 GPT-5.2（复现 100 例）（§5.2–5.3）。
- 关键数字（全文）：
  - §6.7 / Table 8：易、中、难三档替换（随机非支持块、…、与目标相似的块）的正确性都是 0.354，原始为 0.585。
  - §6.8 / Table 9：51 个例子的双支持消融。两条都删时 F1 平均下降 0.493，单删分别是 0.205 和 0.186；19.6% 的例子里联合删除的损害超过较差的那次单删；13.7% 的例子单删不改变答案，双删导致失败。
- 重叠：
  - **T6 部分**：在固定的检索集合里换掉一个元素。不过 REPLACE 用的是破坏性替换（换成非支持块），不是从集合外挑一个可能有益的候选。
  - **T2 部分（弱）**：只检验了双删的非加性，没有检验"删＋加"的分解。
  - T3 低：跨模型只复现了干预类型的排序（§6.6），没有把选出的修改迁移过去。
- 阅读：**全文**（arXiv HTML）。

### 2.4 More Is Not Always Better: Cross-Component Interference in LLM Agent Scaffolding
- 作者：Ming Liu。arXiv 2605.05716（2026-05-07）。https://arxiv.org/abs/2605.05716
- 做了什么：5 个 agent 组件的全部 32 个子集上做全因子实验（HotpotQA、GSM8K）。拟合主效应回归和成对交互模型，计算精确 Shapley 和 Harsanyi 三阶交互，统计次模性违反，比较 8B 与 70B 两个规模。
- 版本差异：OpenAlex 收录的摘要写"Llama-3.1-8B/70B，96 个条件"。arXiv HTML 当前版写"三个模型族、五个规模、118 个配置"，并加入 Qwen2.5-3B/7B 和 Claude Haiku 4.5（§5.3、§7.3）。可见有过一次扩充，执行方没有查具体版本号。
- 关键数字（摘要，OpenAlex 版）：主效应回归 R²=0.916，adj-R²=0.899，LOOCV=0.872；325 次检验中有 183 次违反次模性；三阶协同 INT_3=+0.175（95% CI [+0.003, +0.351]，作者标为探索性）。正文 §6.1 写道，6 参数主效应模型的表现明显好于 16 参数成对模型（BIC）。
- 重叠：
  - **T2 部分**：这正是"加性主效应＋交互"能否解释组合效应的检验，但对象是功能组件，不是同类集合元素的替换。
  - **T6 部分**：在不同规模之间比较哪种组合最优，8B 有害的组合在 70B 有益。
- 阅读：**全文**（检索式阅读 §1–2、§6.1；数值以摘要为准，因为 HTML 里的数值以公式渲染）。

### 2.5 CASI: Credit Assignment via Set Intervention for Agentic Retrieval
- 作者：Xinyi Cheng 等。arXiv 2610.20293（2026-10-14）。https://arxiv.org/abs/2610.20293
- 做了什么：LLM 一次生成多个检索动作、只得到一个集合级奖励。作者保留可重放的快照，在相同条件下评估不同子集，用 Shapley 把集合价值分到各个动作上。
- 关键内容（摘要与 §3.1、§4.2）：
  - 证明 m≥4 时，单个、LOO、全集三个端点一般不能确定 Shapley 分配；只有集合价值加性时，额外的联盟评估才是冗余的。
  - 在 1,200 个请求上做穷举拍卖回放，发现明显的联盟依赖。
  - §4.2 设了"加性相关误差零假设"作为对照。
  - 换成另一种敏感度后端评估时，CASI 不优于 Singleton。
  - 5 次独立训练中，CASI 训练出的策略的留出集价值更高。
- 重叠：
  - **T2 部分**：明确检验了集合价值是否加性，以及单删、LOO 能否代表联盟效应。
  - **T6 部分**：固定的检索动作集合。
  - T3 低：5 次训练只用来比策略价值，不比各策略选中的元素是否一致。
- 阅读：**全文**（检索式阅读 §1、§3.1、§4.2 的小节结构与摘要）。

### 2.6 RepoShapley: Shapley-Enhanced Context Filtering for Repository-Level Code Completion
- 作者：Yu Huo 等。arXiv 2601.03378（2026-01-06）。https://arxiv.org/abs/2601.03378
- 做了什么：离线用 teacher-forced 探测估计每个代码块的有符号效应，构造一个显式包含饱和与干扰的 surrogate game，在小检索集上算精确 Shapley，再在冻结生成器上做有界的后验证，选出解码最优的块组合，最后把保留/丢弃决策蒸馏成控制 token（§3.2–3.4）。
- 关键数字（全文）：
  - 附录 C.2 / Table 8：按 oracle 标签选上下文时，Shapley 版的最佳 ES 比独立似然探测版（CODEFILTER）高 10.45 个百分点。
  - §4.2：CCLongEval Chunk 上，ES 从 77.26 提到 81.29（SC-Base-7B），从 74.19 提到 78.59（Llama-13B）。
- 重叠：
  - **T6 部分**：固定预算上下文的保留/丢弃，明确建模元素间的交互。
  - T4 低：有 oracle 上界与可部署控制器的比较，但上界是按 oracle 标签选择的结果。
  - T3 低：在多个 backbone 上训练控制器，不是迁移同一份选择。
- 阅读：**全文**（检索式阅读 §3、§4.2、附录 C.2）。

### 2.7 Receiver-Specific Interventional Valuation of Semantic Atoms for Budget-Constrained Multi-Agent Communication
- 作者：Danial Dehghani 等。arXiv 2610.21504（2026-10-15）。https://arxiv.org/abs/2610.21504
- 做了什么：在四个接收方的路口基准上，为每个可独立发送的"语义原子"定义有符号价值：送达后会改善还是恶化接收方的决策。价值通过动作前随机化的载荷投递来识别（§III）。发送端用一个 shadow receiver，只基于发送端可得的信息估计效用，再算出 LOO 和 Shapley 价值。
- 关键数字（摘要）：对非可忽略 LOO 效应的符号恢复率 68.4%；估计值与参考 LOO 的 Spearman 为 0.302。预算受限时，按接收方定制的选择优于共享选择和随机选择。预算充足时，穷举子集选择也优于全量发送。
- 重叠：
  - **T4 部分**：可部署估计（只用发送端信息）对照参考 LOO 和穷举子集，有符号效应、预算 K、"全部送出未必最优"。
  - **T6 部分**：同构的固定预算选择。
  - T3 低：只比较了接收方定制与共享选择，没有做跨模型迁移。
- 阅读：**全文**（检索式阅读 §I–III、§IV 设置；数字取自摘要）。

### 2.8 Repairs for Whom? Evaluator-Executor Mismatch in Selecting Repairs for Failed LLM Agents
- 作者：Yijun Liao, Fanwei Liang。arXiv 2610.38610（2026-10-28）。https://arxiv.org/abs/2610.38610
- 做了什么：固定失败轨迹和候选的单步修复（"替换哪一步、换成什么"），用部署 agent 自己的独立 rollout 给每个候选打标签，再度量其他评估器（贪心回放、更强模型、环境 oracle、读日志的裁判）选中的修复损失了多少部署价值。参照是"匹配选择"：用部署 agent 自己的 rollout 来选（§2）。
- 关键数字（全文）：
  - §4：只看 LLM 提出的候选时，贪心回放在 ALFWorld 损失 0.11 [0.07, 0.16]，14B 选择损失 0.20 [0.14, 0.27]。
  - §5：用 14B 的 rollout 为 7B 选修复，每个候选从 1 次增到 20 次 rollout 时，选中修复的部署价值从 0.38 升到 0.63 [0.56, 0.71]。
  - 摘要：两个模型在选出的分歧样本上偏好相反的修复。
- 重叠：
  - **T3 部分（类比）**：一个模型上选出的"替换"放到另一个模型上还剩多少价值，这是直接度量过的。
  - **T4 部分（类比）**：以部署 agent 的 rollout 作参照，比较各种评估器的损失。
  - **T6 部分**：单元素替换。
  - 不是轨迹预测，也不是输入集合。
- 阅读：**全文**（检索式阅读 §1–5）。

### 2.9 筛过但判为低重叠（不写完整卡片）

| 工作 | 理由 | 阅读 |
|---|---|---|
| 2605.16591 How Few-Shot Examples Add Up（ICML 2026） | 只在表示空间检验"加性"：n-shot 函数向量约等于各示例子向量的线性组合，不涉及替换效应或输出损失 | 摘要 |
| 2603.26830 Regression Framework for Prompt Component Impact | 用回归分解提示组件效应，两个模型的 R² 为 72%/77%；不涉及集合替换 | 摘要 |
| 2602.08294 When Does Context Help? | 理论上把上下文效应写成加性的误差修正向量；不涉及替换或跨模型 | 摘要 |
| 2601.21803 RAG-E（EMNLP Findings 2026） | 生成器使用的文档与检索排序不一致，依模型而异；只做归因，不做替换 | 摘要 |
| NeurIPS 2026 #36573 slides "How Much Evidence Should RA-ICL Use…" | 研究检索预算 k 的规律和跨阅读器的条件迁移；不是单元素替换 | 幻灯片全文 |
| 2610.31095 To Route or to Adapt?（nuPlan） | 逐场景挑最佳专家的 oracle，只把平均偏移降低 0.9 m（摘要）；选的是模型，不是输入 | 摘要 |
| 2609.14997 Learned-Mode AV-Traffic Pairing | 边际保持的配对干预改变了规划决策，但 actor 级指标不变；不是对象集合修改 | 摘要 |
| 2606.31106 What Probing Reveals… | 线性探测加定向扰动；不是输入对象集合修改 | 摘要 |
| 2606.21344 Mind the Noise | 只有噪声敏感性（1.3×–3.9×），没有对象增删 | 摘要 |
| 2608.17882 ControlledShifts / 2511.10411 LongComp | 分布偏移的鲁棒性基准；不是对象集合修改 | 摘要 |
| 2609.32157 CausalDriveBench | 面向 VLA 的因果 QA，区分 active、dormant、distractor 实体；不是对冻结预测器的输入修改 | 摘要 |
| 2609.37871 ExceptionDrive | 在图像里编辑插入危险物；插入物不是同场景截断对象，度量也不用真值 | 摘要 |
| 2604.21479 Frozen LLMs as Map-Aware Reasoners（IV 2026） | 消融时依次加入邻居轨迹和地图；作为模块消融，不是逐对象修改 | 摘要 |
| 2605.13646 CaAD / 2603.21104 CounterScene / 2610.00859 CtrlWAM / 2605.26350 / 2604.27540 | 主题相邻（因果建模、反事实生成、ICL 示例扰动），与 T1–T6 都不直接对应 | 摘要 |
| "Unveiling Transferability in Trajectory Prediction via Latent Scene Embeddings"（LNCS 2026，Westny 等） | 从标题看是跨数据集迁移；OpenAlex 没有摘要，未取得全文 | 仅标题 |

---

## 3. 第 3 节已知工作的更新情况

| 工作 | 新版本 | 正文是否公开 | 新增内容（执行方所见） |
|---|---|---|---|
| **Beyond Accuracy / Right Results, Wrong Reasons**（NeurIPS 2026 E&D；项目页 beyond-accuracy.github.io） | 公开渠道有两个标题。NeurIPS 虚拟海报页（poster/139732，Sydney，2026-12-08）用 "Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting"；项目页、GitHub README 和 BibTeX 用 "Beyond Accuracy: Auditing Agent-Removal Sensitivity in Motion Forecasting"。 | **否**。项目页标注 "Paper (soon)"。README 的论文链接指向 OpenReview forum `7axaNwvSMD`，该页要求浏览器人机验证，API 返回 403，执行方没有绕过。arXiv（标题和摘要关键词）、OpenAlex 都没有收录；Semantic Scholar 查询时 429。papers.nips.cc 的 2026 索引返回 404。 | ① **最优单删收益**：公开材料只定义了有符号 Δ_i（负值表示删掉后预测变好），没有报告"最优单删收益"的数值。② **补入或替换**：没有。dummy injection 只用作稳定性扰动（ρ=0.55，AV2）。公开代码（repo `beyond-accuracy/beyond-accuracy`，唯一一次提交 2026-10-19 "Initial commit"）里，`loo_analyzer.py` 只实现了单 LOO 和 top-k、随机、bottom-k 组删除，`max_num_agents=32`。③ **跨模型一致性**：有。5 个架构（AutoBot、Wayformer、MTR、DeMo、ForecastMAE）的平均两两 Spearman ρ 在 AV2 上 0.026（最大 0.055），在 Waymo 上 0.021（最大 0.032）。④ **跨种子**：项目页写"每个架构再训 2 个种子（15 个 Waymo checkpoint）"，确认接近零的一致性不是单次训练造成的；README 和 HF 数据卡写的是发布的 checkpoint 均用 seed 42。⑤ 其他：Faithfulness 检验中，top-5、随机 5 个、bottom-5 组删除严格排序的比例为 67%/63%（AV2/Waymo，机会 1/6）；按距离或注意力排序时这一比例约 0.20；LOO top-1 与 MC-Shapley top-1 的一致率为 49.4%/48.9%；Prec@1 是机会值（0.137）的 2.3–3.5 倍；按场景计数 Waymo 44,058、AV2 22,979。⑥ **两个版本的措辞不一致**：NeurIPS 摘要写"in 17.4% of scenes, all five models unanimously identify the same non-causal agent as top-1"；项目页写"in 17.4% of scenes … no model selects any majority-labeled causal agent as its top-1, and in 0.65% all five select the same non-causal agent"。以上数字均来自项目页、README 和海报页，执行方没有读到论文正文。 |
| **Super Agents and Confounders**（arXiv 2604.03463） | **有**。v2 于 2026-10-22 发布（v1 是 2026-04-03），journal ref 新增 IROS 2026。 | 是（arXiv PDF/HTML） | 用 pdftotext 对 v1/v2 做了词级 diff，结果是相机就绪稿的编辑性修改：加入 IROS 页眉与版权行；全文的 "IB" 统一改成 "CIB"（MTR+CIB 等）；Super Agent 集合的形式定义（式 3）挪到前面；新增 Table（插入曲线）三行的解释，分别是"右端点、最小值、左端点"；BeTop 的联合预测实验补充了"在三个种子上训练"；删去了一处对 CRiTIC 和 CaDeT 的提及；各表的数值没有变化（Table II、VI 的数值在 v1 和 v2 中相同）。diff 里没有看到新增实验。图片未比对。OpenAlex 和 Semantic Scholar 上被引为 0，WebSearch 也没有找到后续工作。 |
| **Selective Social-Interaction via Individual Importance**（arXiv 2506.18291） | 无（只有 v1，2025-06-23，MIRU 2025） | 是 | 无。OpenAlex 被引为 0。 |
| **Zenodo 23266553**（Model-aware neighbor selection…） | 无（v1，2026-10-09，Software） | **否**。仍处于 Embargoed，页面写文件将于 2027-10-09 公开，理由是"once the manuscript is accepted"。 | 作者 Peisen Yang（同济大学嘉定校区）。arXiv 作者检索 `au:Yang_Peisen` 返回 0；标题和摘要关键词（"sensitivity distillation"、"leave-one-agent-out"）在 arXiv 上没有命中同一工作；OpenReview 因人机验证没有查。**新发现的事实**：OpenAlex 另外收录了一个同名记录，DOI 10.5281/zenodo.23261714，2026-10-09。直接访问 zenodo.org/records/23261714 返回 404，records/23261715 返回 **410（Gone）**；通过 zenodo.org/doi/… 落地时被 Zenodo 以"unusual traffic"拦截（403），没能确认这个 DOI 现在指向哪里。 |
| **Zenodo 23261308**（CauseGuard） | 无（v1，2026-10-09，Software） | **否**。禁运到 2027-10-09，理由同上；页面显示 21 次浏览、0 次下载。 | 作者同上。arXiv 上标题检索 `ti:CauseGuard` 为 0。OpenAlex 另外收录一个同名 DOI 10.5281/zenodo.23255636：records/23255636 返回 404，records/23255637 返回 **410**，落地页同样被 403 拦截。 |
| You Mostly Walk Alone（2110.05304） | 无（只有 v1，2021） | 是 | 2025-06 以后的 6 篇引用（OpenAlex）都是行人预测或综述，没有 T1–T3 层面的重叠。 |
| CausalAgents（2207.03586） | 无（v2，2022-10） | 是 | 2025-06 以后的引用里与本轮相关的是 2609.22582（见 2.2，T5 部分）；其余（ControlledShifts、LongComp、2606.31106 等）为低重叠。 |
| Self-Supervised Relevance Modelling（2606.10688） | v2 是 2026-06-17，之后没有新版本 | 是 | 无新增。OpenAlex 被引为 0。 |
| Dynamic Model Selection（2511.00126） | 无（只有 v1） | 是 | 只有 1 篇引用（综述）。 |
| RDAR（2509.19789） | 无（只有 v1） | 是 | WebSearch 结果显示有 NeurIPS 2025 的虚拟页（neurips.cc/virtual/2025/124005），执行方没有打开核实。OpenAlex 的 3 篇引用都不相关。 |
| CBP（2104.09959） | 无（v2，2021） | 是 | 2025-06 以后的 18 篇引用里没有 T1–T4 重叠。 |

---

## 4. 检索记录

### 4.1 被拒与限流（均已记录，没有绕过）
- **OpenReview**：forum 页返回人机验证页（HTTP 200，但正文是验证提示）；`api2.openreview.net/notes` 返回 403。没有使用登录或其他方式规避。
- **Zenodo REST API**（`/api/records/…`）返回 403（"unusual traffic from your network"）。记录页 HTML 和 OAI-PMH 起初可以访问。之后 `zenodo.org/doi/…` 落地页也返回 403，执行方随即停止访问 Zenodo。CauseGuard 的 OAI-PMH 请求返回 422。
- **arXiv export API**：约 16:44 起返回 429 或空响应，之后改用 arxiv.org 网页检索和 OpenAlex 取摘要。arxiv.org 网页检索约 16:53 起返回 HTTP 400，于是停止使用。
- **Semantic Scholar API**（无 key）：早先的引用查询成功，约 16:47 起返回 429。
- **papers.nips.cc** 的 2026 索引返回 404（尚未上线）。

### 4.2 执行方自身的两处操作失误（已更正）
- 有一次 `sed` 误把日志里所有"ok"状态改成了"HTTP 403"，已经用脚本恢复。被误改的只有状态列，查询内容没有变化。
- OpenAlex 被引查询第一次传了两个 `filter=` 参数，引用过滤因此失效，返回结果无关。这些行在日志中标为"malformed…discarded"，之后用正确参数重查。

### 4.3 主题覆盖与停止情况
- T1、T3、T5（驾驶）：arXiv 网页检索约 20 个查询，arXiv API 约 25 个，OpenAlex 6 个，WebSearch 8 个，另外从 8 篇已知工作出发做了被引追踪（OpenAlex 加 Semantic Scholar）。本轮在驾驶领域新找到的部分重叠只有 CADET 和 Beyond the Leaderboard 两篇，之后各查询结果里连续出现的都是已知工作或低重叠，满足了停止条件。
- T4：没有找到新的驾驶领域工作，部分重叠都来自非驾驶类比（2.7、2.8）。
- T2、T6：arXiv 网页检索 10 个查询加 WebSearch 5 个。按读到的顺序，最后约 10 篇里没有新的部分重叠（RA-ICL 幻灯片、Lauziere 回归框架、RAG-E、ICL 示例扰动等都是低重叠），停止。
- WebSearch（内置，约 16:40–16:55，未逐条记时，每次返回约 10 个链接）用过的查询：frozen predictor 补入/替换/截断 K；agent-removal sensitivity LOO；agent selection oracle vs learned selector；Shapley 跨种子一致性；加性、datamodels、in-context 交换；RAG 替换一条段落与跨模型；随机删除分布与种子方差零参照；nuPlan 规划器输入选择的 oracle 上界；agent 数 K 的消融；注入攻击与跨模型迁移；Super Agents 的后续；UniTraj AutoBot/Wayformer 的 agent masking；驾驶中的 Rashomon；RAG 最优子集跨 LLM 迁移；ICL 示例交换与跨模型迁移；CVF/PMLR/NeurIPS/CoRL 站内检索（allowed_domains）；"agent importance … frozen model 2026"（extended 模式）。

### 4.4 逐条请求日志（脚本自动记录）
| # | 时间 | 站点/接口 | 查询 / URL | 结果数（arXiv/OpenAlex/S2 为命中总数；fetch 为抽取字符数） | 状态 |
|---|---|---|---|---|---|
| 1 | 16:35 | arXiv API id_list | `2604.03463,2506.18291,2110.05304,2207.03586,2606.10688,2511.00126,2509.19789,2104.09959` | - | HTTP 200 |
| 2 | 16:35 | arXiv API id_list | `2604.03463,2506.18291,2110.05304,2207.03586,2606.10688,2511.00126,2509.19789,2104.09959` | - | HTTP 200 |
| 3 | 16:36 | arXiv API id_list | `2604.03463,2506.18291,2110.05304,2207.03586,2606.10688,2511.00126,2509.19789,2104.09959` | - | HTTP 200 |
| 4 | 16:36 | arXiv API id_list | `2604.03463,2506.18291,2110.05304,2207.03586,2606.10688,2511.00126,2509.19789,2104.09959` | - | HTTP 200 |
| 5 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2604.03463` | 5345 | HTTP 200 |
| 6 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2506.18291` | 4390 | HTTP 200 |
| 7 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2110.05304` | 4996 | HTTP 200 |
| 8 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2207.03586` | 5519 | HTTP 200 |
| 9 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2606.10688` | 4984 | HTTP 200 |
| 10 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2511.00126` | 5472 | HTTP 200 |
| 11 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2509.19789` | 4905 | HTTP 200 |
| 12 | 16:36 | arXiv abs page | `https://arxiv.org/abs/2104.09959` | 4841 | HTTP 200 |
| 13 | 16:36 | arXiv PDF | `https://arxiv.org/pdf/2604.03463v1` | 1382039 | HTTP 200 |
| 14 | 16:36 | arXiv PDF | `https://arxiv.org/pdf/2604.03463v2` | 1310653 | HTTP 200 |
| 15 | 16:37 | project page | `https://beyond-accuracy.github.io/` | 9823 | HTTP 200 |
| 16 | 16:37 | arXiv API | `ti:"agent-removal sensitivity"` | 0 | ok |
| 17 | 16:37 | arXiv API | `ti:"Right Results, Wrong Reasons"` | 0 | ok |
| 18 | 16:37 | arXiv API | `abs:"LOO Reliance Audit"` | 0 | ok |
| 19 | 16:37 | arXiv API | `au:Hwang_Soonmin AND cat:cs.CV` | 9 | ok |
| 20 | 16:37 | GitHub repo page | `https://github.com/beyond-accuracy/beyond-accuracy` | 9806 | HTTP 200 |
| 21 | 16:37 | OpenReview API v2 | `https://api2.openreview.net/notes?forum=7axaNwvSMD` | 0 | HTTP 403 |
| 22 | 16:37 | OpenReview forum | `https://openreview.net/forum?id=7axaNwvSMD` | 296 | HTTP 200 |
| 23 | 16:37 | GitHub raw README | `https://raw.githubusercontent.com/beyond-accuracy/beyond-accuracy/main/README.md` | 7052 | HTTP 200 |
| 24 | 16:38 | HF dataset card | `https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores` | 17587 | HTTP 200 |
| 25 | 16:38 | GitHub API | `repo tree+commits beyond-accuracy` | - | ok |
| 26 | 16:38 | GitHub raw | `loo_analyzer.py, loo_analysis.py` | - | ok |
| 27 | 16:38 | Zenodo API | `records/23266553` | - | HTTP 403 |
| 28 | 16:38 | Zenodo API | `records/23261308` | - | HTTP 403 |
| 29 | 16:38 | Zenodo record page | `https://zenodo.org/records/23266553` | 4880 | HTTP 200 |
| 30 | 16:38 | Zenodo OAI-PMH | `https://zenodo.org/oai2d?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:zenodo.org:23266553` | 2689 | HTTP 200 |
| 31 | 16:39 | Zenodo OAI-PMH | `https://zenodo.org/oai2d?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:zenodo.org:23261308` | 0 | HTTP 422 |
| 32 | 16:39 | Zenodo record page | `https://zenodo.org/records/23261308` | 4406 | HTTP 200 |
| 33 | 16:39 | arXiv API | `au:Yang_Peisen` | 0 | ok |
| 34 | 16:39 | arXiv API | `abs:"sensitivity distillation" AND abs:forecast*` | 0 | ok |
| 35 | 16:39 | arXiv API | `ti:CauseGuard` | 0 | ok |
| 36 | 16:39 | arXiv API | `abs:"leave-one-agent-out"` | 2 | ok |
| 37 | 16:39 | OpenAlex | `leave-one-agent-out sensitivity distillation neighbor selection` | 1179 | ok |
| 38 | 16:39 | OpenAlex | `CauseGuard mechanism-consistency attribution motion forecasting` | 2 | ok |
| 39 | 16:40 | Zenodo record page | `https://zenodo.org/records/23261714` | 0 | HTTP 404 |
| 40 | 16:40 | Zenodo record page | `https://zenodo.org/records/23255636` | 0 | HTTP 404 |
| 41 | 16:40 | Zenodo record page | `https://zenodo.org/records/23261715` | 0 | HTTP 410 |
| 42 | 16:40 | Zenodo record page | `https://zenodo.org/records/23255637` | 0 | HTTP 410 |
| 43 | 16:40 | doi.org resolver | `10.5281/zenodo.{23261714,23255636,23266552,23261309}` | - | ok |
| 44 | 16:41 | Zenodo DOI landing | `zenodo.org/doi/10.5281/zenodo.{23261714,23255636,23266552}` | - | HTTP 403 (unusual traffic) |
| 45 | 16:41 | Semantic Scholar citations | `2604.03463` | 0 | ok |
| 46 | 16:41 | Semantic Scholar citations | `2110.05304` | 39 | ok |
| 47 | 16:41 | Semantic Scholar citations | `2207.03586` | 32 | ok |
| 48 | 16:41 | OpenAlex works by arXiv DOI | `8 known works` | - | ok |
| 49 | 16:41 | OpenAlex cites | `W3207399738&filter=from_publication_date:2025-06-01` | 42318963 | malformed query (duplicate filter param) - discarded |
| 50 | 16:41 | OpenAlex cites | `W4285045094&filter=from_publication_date:2025-06-01` | 42318963 | malformed query (duplicate filter param) - discarded |
| 51 | 16:41 | OpenAlex cites | `W4416256068&filter=from_publication_date:2025-06-01` | 42318963 | malformed query (duplicate filter param) - discarded |
| 52 | 16:41 | OpenAlex cites | `W3154627369&filter=from_publication_date:2025-06-01` | 42318963 | malformed query (duplicate filter param) - discarded |
| 53 | 16:41 | OpenAlex cites | `W4415935661&filter=from_publication_date:2025-06-01` | 42318963 | malformed query (duplicate filter param) - discarded |
| 54 | 16:42 | OpenAlex cites | `W3207399738,from_publication_date:2025-06-01` | 6 | ok |
| 55 | 16:42 | OpenAlex cites | `W4285045094,from_publication_date:2025-06-01` | 5 | ok |
| 56 | 16:42 | OpenAlex cites | `W4416256068,from_publication_date:2025-06-01` | 3 | ok |
| 57 | 16:42 | OpenAlex cites | `W3154627369,from_publication_date:2025-06-01` | 18 | ok |
| 58 | 16:42 | OpenAlex cites | `W4415935661,from_publication_date:2025-06-01` | 1 | ok |
| 59 | 16:42 | OpenAlex cites | `W7151283880,from_publication_date:2025-06-01` | 0 | ok |
| 60 | 16:42 | OpenAlex cites | `W6892000034,from_publication_date:2025-06-01` | 0 | ok |
| 61 | 16:42 | OpenAlex cites | `W7164201298,from_publication_date:2025-06-01` | 0 | ok |
| 62 | 16:42 | arXiv API | `(abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction") AND (abs:"agent selection" OR abs:"neighbor selection" OR abs:"neighbour selection" OR abs:"agent relevance" OR abs:"relevant agents")` | 5 | ok |
| 63 | 16:42 | arXiv API | `(abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction") AND (abs:counterfactual) AND (abs:agent OR abs:agents)` | 5 | ok |
| 64 | 16:42 | arXiv API | `(abs:"trajectory prediction" OR abs:"motion forecasting" OR abs:"motion prediction") AND (abs:"agent removal" OR abs:"removing agents" OR abs:"agent masking" OR abs:"leave-one-out" OR abs:"agent deletion")` | 1 | ok |
| 65 | 16:42 | arXiv API | `(abs:"trajectory prediction" OR abs:"motion forecasting") AND (abs:"top-k" OR abs:"nearest" OR abs:"truncat*") AND (abs:agents) AND (abs:context OR abs:budget)` | 0 | ok |
| 66 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:"agent selection"` | 0 | ok |
| 67 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:"neighbor selection"` | 0 | ok |
| 68 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:"relevant agents"` | 2 | ok |
| 69 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:counterfactual` | 10 | ok |
| 70 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:"leave-one-out"` | 0 | ok |
| 71 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:removal` | 21 | ok |
| 72 | 16:43 | arXiv API | `abs:"trajectory prediction" AND abs:"surrounding agents"` | 42 | ok |
| 73 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:"agent selection"` | 0 | ok |
| 74 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:"neighbor selection"` | 0 | ok |
| 75 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:"relevant agents"` | 2 | ok |
| 76 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:counterfactual` | 2 | ok |
| 77 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:"leave-one-out"` | 0 | ok |
| 78 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:removal` | 4 | ok |
| 79 | 16:43 | arXiv API | `abs:"motion forecasting" AND abs:"surrounding agents"` | 12 | ok |
| 80 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:"agent selection"` | 0 | ok |
| 81 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:"neighbor selection"` | 0 | ok |
| 82 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:"relevant agents"` | 0 | HTTP 429 |
| 83 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:counterfactual` | 0 | HTTP 429 |
| 84 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:"leave-one-out"` | 0 | HTTP 429 |
| 85 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:removal` | 0 | HTTP 429 |
| 86 | 16:43 | arXiv API | `abs:"motion prediction" AND abs:"surrounding agents"` | 0 | HTTP 429 |
| 87 | 16:43 | OpenAlex | `trajectory prediction agent selection frozen predictor&filter=from_publication_date:2026-05-15` | 5385 | ok |
| 88 | 16:43 | OpenAlex | `motion forecasting surrounding agents removal sensitivity&filter=from_publication_date:2026-05-15` | 258 | ok |
| 89 | 16:44 | OpenAlex | `trajectory prediction neighbor selection context budget top-K agents&filter=from_publication_date:2026-05-15` | 900 | ok |
| 90 | 16:44 | OpenAlex | `motion forecasting counterfactual agent insertion&filter=from_publication_date:2026-05-15` | 33 | ok |
| 91 | 16:44 | OpenAlex | `trajectory prediction which agents matter attribution&filter=from_publication_date:2026-05-15` | 3574 | ok |
| 92 | 16:44 | OpenAlex | `agent relevance autonomous driving prediction planning subset&filter=from_publication_date:2026-05-15` | 1060 | ok |
| 93 | 16:44 | NeurIPS virtual poster | `https://neurips.cc/virtual/2026/poster/139732` | 3834 | HTTP 200 |
| 94 | 16:44 | Semantic Scholar API | `Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting` | 0 | HTTP 429 |
| 95 | 16:45 | Semantic Scholar API | `Beyond Accuracy Auditing Agent-Removal Sensitivity Motion Forecasting` | 0 | HTTP 429 |
| 96 | 16:45 | OpenAlex | `Auditing Behavioral Reliance in Motion Forecasting` | 3575 | ok |
| 97 | 16:45 | OpenAlex | `Auditing Agent-Removal Sensitivity in Motion Forecasting` | 1050 | ok |
| 98 | 16:45 | NeurIPS proceedings index | `https://papers.nips.cc/paper_files/paper/2026` | 0 | HTTP 404 |
| 99 | 16:45 | arXiv API id_list | `2609.22582,2606.31106,2608.17882,2606.21344,2609.14997,2605.13646,2606.14438,2608.04896,2511.10411,2603.06231,2603.24155,2605.08572,2409.11696` | - | HTTP 429 |
| 100 | 16:46 | arXiv API id_list | `2609.22582,2606.31106,2608.17882,2606.21344,2609.14997,2605.13646,2606.14438,2608.04896,2511.10411,2603.06231,2603.24155,2605.08572,2409.11696,2605.16591,2604.05467,2604.27540,2602.08294,2510.14677` | - | HTTP 429 |
| 101 | 16:46 | OpenAlex by arXiv DOI | `2609.22582,2606.31106,2608.17882,2606.21344,2609.14997,2605.13646,2606.14438,2608.04896,2511.10411,2603.06231,2603.24155,2605.08572,2409.11696,2605.16591,2604.05467,2604.27540,2602.08294,2510.14677` | 17 | ok |
| 102 | 16:46 | arXiv web search (abstract field) | `"trajectory prediction" agents removal` | 5 | HTTP 200 |
| 103 | 16:47 | arXiv web search (abstract field) | `"motion forecasting" agents` | 99 | HTTP 200 |
| 104 | 16:47 | arXiv web search (abstract field) | `"trajectory prediction" "surrounding agents" importance` | 4 | HTTP 200 |
| 105 | 16:47 | arXiv web search (abstract field) | `"trajectory prediction" neighbors selection` | 7 | HTTP 200 |
| 106 | 16:47 | arXiv web search (abstract field) | `"motion prediction" agents interaction attribution` | 1 | HTTP 200 |
| 107 | 16:47 | arXiv web search (abstract field) | `"trajectory prediction" Shapley` | 4 | HTTP 200 |
| 108 | 16:47 | arXiv web search (abstract field) | `"trajectory prediction" seeds` | 7 | HTTP 200 |
| 109 | 16:47 | arXiv web search (abstract field) | `"agent selection" driving` | 12 | HTTP 200 |
| 110 | 16:47 | arXiv web search (abstract field) | `"leave-one-out" agent` | 38 | HTTP 200 |
| 111 | 16:48 | arXiv web search (abstract field) | `counterfactual agent driving prediction` | 24 | HTTP 200 |
| 112 | 16:48 | arXiv web search (abstract field) | `"trajectory prediction" adversarial transfer` | 2 | HTTP 200 |
| 113 | 16:48 | arXiv web search (abstract field) | `retrieval swap passage additive` | 0 | HTTP 200 |
| 114 | 16:48 | arXiv web search (abstract field) | `in-context example selection transfer across models` | 15 | HTTP 200 |
| 115 | 16:48 | arXiv web search (abstract field) | `demonstration replacement interaction` | 826 | HTTP 200 |
| 116 | 16:48 | arXiv web search (abstract field) | `datamodels context` | 3 | HTTP 200 |
| 117 | 16:48 | arXiv web search (abstract field) | `context attribution interaction additivity` | 67 | HTTP 200 |
| 118 | 16:48 | arXiv web search (abstract field) | `retrieved documents replace one transfer models` | 3 | HTTP 200 |
| 119 | 16:49 | arXiv web search (abstract field) | `Shapley interaction retrieval` | 11 | HTTP 200 |
| 120 | 16:49 | arXiv web search (abstract field) | `feature selection swap one feature` | 17 | HTTP 200 |
| 121 | 16:49 | arXiv web search (abstract field) | `subset selection oracle hindsight gap` | 0 | HTTP 200 |
| 122 | 16:49 | arXiv web search (abstract field) | `set intervention credit` | 40 | HTTP 200 |
| 123 | 16:49 | OpenAlex by arXiv DOI | `2610.09174,2603.21104,2610.20293,2610.21504,2601.21803,2601.03378,2605.05716,2609.30734,2610.00859,2609.37871` | 9 | ok |
| 124 | 16:50 | NeurIPS slides PDF | `https://neurips.cc/media/neurips-2026/Slides/149872.pdf` | 1543828 | HTTP 200 |
| 125 | 16:50 | arXiv HTML full text | `https://arxiv.org/html/2606.14438` | 72219 | HTTP 200 |
| 126 | 16:51 | OpenAlex title.search | `Unveiling Transferability in Trajectory Prediction via Latent Scene Embeddings` | - | ok |
| 127 | 16:51 | OpenAlex title.search | `Intelligent Perception-to-Control Pipelines: Integrating Context-aware Object Ranking and Explainable Fault Diagnosis` | - | ok |
| 128 | 16:51 | arXiv web search (abstract field) | `oracle agents selection prediction` | 25 | HTTP 200 |
| 129 | 16:51 | arXiv web search (abstract field) | `oracle selection trajectory` | 102 | HTTP 200 |
| 130 | 16:51 | arXiv web search (abstract field) | `"agent relevance"` | 11 | HTTP 200 |
| 131 | 16:51 | arXiv web search (abstract field) | `"relevant agents" planning` | 2 | HTTP 200 |
| 132 | 16:51 | arXiv web search (abstract field) | `"context selection" driving` | 1 | HTTP 200 |
| 133 | 16:51 | arXiv web search (abstract field) | `"neighbor selection" vehicle` | 0 | HTTP 200 |
| 134 | 16:52 | arXiv web search (abstract field) | `"surrounding agents" robustness` | 24 | HTTP 200 |
| 135 | 16:52 | arXiv web search (abstract field) | `"agent dropout" prediction` | 0 | HTTP 200 |
| 136 | 16:52 | arXiv web search (abstract field) | `"non-causal agents"` | 3 | HTTP 200 |
| 137 | 16:52 | arXiv web search (abstract field) | `"causal agents" Waymo` | 1 | HTTP 200 |
| 138 | 16:52 | OpenAlex by arXiv DOI | `2606.00857,2610.38610,2610.31095,2604.00402,2609.20480,2605.26350` | 6 | ok |
| 139 | 16:52 | arXiv HTML full text | `https://arxiv.org/html/2604.05467` | 64824 | HTTP 200 |
| 140 | 16:52 | arXiv HTML full text | `https://arxiv.org/html/2605.05716` | 48136 | HTTP 200 |
| 141 | 16:53 | arXiv HTML full text | `https://arxiv.org/html/2610.38610` | 120764 | HTTP 200 |
| 142 | 16:53 | arXiv HTML full text | `https://arxiv.org/html/2610.21504` | 37000 | HTTP 200 |
| 143 | 16:53 | arXiv HTML full text | `https://arxiv.org/html/2610.20293` | 60500 | HTTP 200 |
| 144 | 16:53 | arXiv HTML full text | `https://arxiv.org/html/2601.03378` | 89995 | HTTP 200 |
| 145 | 16:54 | arXiv web search (abstract field) | `Lauziere` | ? | HTTP 400 |
| 146 | 16:54 | arXiv web search (abstract field) | `"pairwise interaction" prompt components` | ? | HTTP 400 |
| 147 | 16:54 | arXiv web search (abstract field) | `Lauziere Kushner` | ? | HTTP 400 |
| 148 | 16:54 | OpenAlex | `Lauziere Daugherty Kushner prompt component interaction` | 0 | ok |
| 149 | 16:54 | OpenAlex by arXiv DOI | `2603.26830,2609.22582` | 2 | ok |
| 150 | 16:55 | OpenAlex by arXiv DOI | `2609.32157,2604.21479` | 2 | ok |
