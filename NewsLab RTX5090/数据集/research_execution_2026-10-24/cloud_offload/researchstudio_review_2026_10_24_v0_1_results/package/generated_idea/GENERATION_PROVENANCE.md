# Generation provenance — 有限上下文提案 v1

## 1. 任务与隔离边界

- 执行日期：2026-10-24（UTC）。
- 执行者：本次会话的云端子代理 `/root/generate_researchstudio_proposal`，使用现有会话模型；未另选外部模型或外部 LLM 服务。
- 任务授权：父任务转述用户要求“你也可以把我们的想法给他，看看他生成的创新点+实现路径+差异化分析是什么样子的，然后和我们的比较一下”。
- 本地工作位置指**本次云端执行环境**，不是用户 PC；未连接共享生产服务器，未查看或改变其任务。
- 唯一读入的项目内容为 `inputs/IDEA_ONLY_SEED.md`。未读本项目其他 brief、详细设计、既有评审、结果、数据、检查点、当前生产状态或包含项目结果的 manifest；未读取父代理的历史会话或记忆。
- 在上述限制下，允许读取指定公开 repo snapshot 内的 Idea Spark 文本和公开主源文献。文件名清单仅在公开 skill 目录内枚举，不枚举项目 siblings。
- 此独立性只是**相对于项目详细设计的有限上下文隔离**。同一模型家族、同一 seed 和明确框架导致非独立误差；不是人类独立专家，不是双盲评审，不是对 skill 增益的随机／受控测试，不是 Microsoft 对项目的背书。

## 2. 框架版本和读取记录

父任务指定的 public snapshot commit：`063f10088af49909e1a4a7ea8d29efe19633f34e`。

只按该指定快照读取文本。本子任务没有运行 Git 来独立验证整个 checkout 与 commit 的逐文件对应关系；下列实际文件 SHA-256 固定了读入内容。快照根：

`repo_snapshot/ResearchStudio-Idea/skills/idea_spark/`

| 读入文件 | SHA-256 | 使用方式 |
|---|---|---|
| `inputs/IDEA_ONLY_SEED.md`（项目根相对路径） | `c8c55418dbbb24f8275302ab5f93b879766e0be9da0d10c7217d0aec2a0e5add` | 唯一项目 seed；完整读取 |
| `SKILL.md` | `faac4554739140da5acae879ac570cc31386a4282f671ba6d99a392d66f9f951` | 完整读取；贡献形状、证伪、未知成本、退役规则与完成条件边界 |
| `references/ideation-patterns/overview.md` | `20014a5167c41a0a71b492bb4b20e25947b4cf30c7f86234c020e8d45f7450b2` | 读取模式概览；选择单个诊断 anchor |
| `references/ideation-patterns/controlled_diagnostic_design.md` | `6eb00c3e1536238e9e7120479a156b73fcf649c8b20b7615069a463225dbf7c5` | 单独完整读取；控制混杂、朴素基线、可被推翻的测量 |
| `references/host-runbook.md` | `1c3f73dca33f785712ae2d62f130f23a0109a632a41fa1af4887cfcf7d8bc9a3` | 阅读返回的上下文／执行规则文本；工具大输出截断，未声称完整消费全部文件 |
| `references/ideation-sub-patterns/overview.md` | `bef036e8aed185e598f98caf45984b2444b47a45e3f35babe3bb038ff006a8fa` | 曾请求读取，合并返回发生截断；不依赖其未显示段落，不指派 C## 子模式 |
| `references/system-prompts/critique.txt` | `920989f7902adc7dfd92c946ede5bb21b8e4ff248d6d0f13ae2a205935997fd2` | 部分读取后针对 novelty／retired／hard-floor 段落定位复核；未声称执行其审核流程 |
| `references/system-prompts/implementability_audit.txt` | `521871e5323b24694fbf6c2bd6bc5d090e3b9b596dbb8260dcd1ce8fca1b06f6` | 输入→操作→输出、未绑定参数与核心缺失区别、预算未知处理；未运行独立 audit |
| `references/system-prompts/technical_review.txt` | `8446401ff4ea4ea6b3f486c4e221b9de3c323451e3afd779459cd096b7b5bc8a` | 评估独立性、公式一致性、来源忠实性边界；未运行技术审核 gate |

### 明确的适配，而不是完整软件运行

1. **使用的文本结构：** 瓶颈 → 候选贡献选择 → 可实施机制 → 主源碰撞 → 最小证伪 → 资源与缺口。只保留一个经验诊断主贡献。
2. **未执行：** `scripts/run.py`、安装脚本、任意仓库程序、API／凭据配置、外部 LLM、ResearchStudio navigator、随机 sibling 抽样、quality request/receipt、独立审稿代理、自动 coherence gate、公式 dry-run、实验、PDF 渲染或 DONE 验证。没有生成伪造的流程回执。
3. 本稿是**prompt-only / text-framework adaptation**，不是 ResearchStudio 全流水线产物；不能标为“通过 ResearchStudio 验证”。只做了作者侧文本一致性检查与文件哈希检查。
4. `SKILL.md` 和 `critique.txt` 已将 Reject-lesson／anti-pattern 的硬门槛退役。本稿不把历史 pattern 卡中的 Oral/Reject 描述当真实审稿证据或决策门槛，也不据此编造“审稿人已拒绝该方向”。
5. `critique.txt` 中 `no_threat_found` 相关默认前进语义在本次适配中被**明确覆盖**：有限检索未命中同机制只记为 **unresolved／未决**，不能写成原创性成立。近邻主源实际命中后直接收窄贡献。
6. 原框架要求完整全流程调用隔离、请求指纹及执行证据；本次没有满足这些 full-run 完成条件，且不伪称满足。输入隔离靠 seed-only 子任务与最终冻结哈希实现，审核质量仍是未验证的。

## 3. 公开检索与证据范围

检索只发送通用研究词或公开论文标题，未上传 seed 文本、项目文件、私有数据、凭据或检查点。使用公开 Web 搜索／页面读取；搜索结果中出现的聚合站与摘要站只用于发现候选，不作为最终技术结论的主源。未提交到第三方模型评审或代码服务。

本次搜索词包括以下通用查询（按实际使用记录，非事后声称穷尽）：

- `trajectory prediction agent selection nearest neighbors counterfactual importance removal agents paper`
- `AutoBot Latent Variable Sequential Set Transformers joint multi agent motion prediction paper`
- `Wayformer Motion Forecasting via Simple Efficient Attention Networks paper`
- `"You Mostly Walk Alone" trajectory prediction arxiv`
- `"Wayformer" "nearest" "agents"`
- `trajectory prediction agent selection counterfactual input budget swapping neighbors`
- `Wayformer Motion Forecasting via Simple Efficient Attention Networks arxiv 2207`
- `trajectory prediction "agent selection" "counterfactual"`
- `motion forecasting "agent selection" "budget" nearest`
- `"trajectory prediction" "agent selection" physical coefficient`
- `"CausalAgents" motion forecasting benchmark`
- `"trajectory prediction" "neighbor selection" "learned"`

### 最终依赖的主源与阅读深度

| 主源 | 页面／版本 | 实际核查范围与用途 |
|---|---|---|
| AutoBots | [arXiv:2104.00563](https://arxiv.org/abs/2104.00563)，原论文 PDF | 摘要与论文开头；核查既定骨干背景，不推断本项目实现配置 |
| Wayformer | [arXiv HTML v1](https://arxiv.org/html/2207.05844v1) | 摘要、正文背景、配置相关定位；不将公开配置移植成项目已知事实 |
| You Mostly Walk Alone | [arXiv:2110.05304](https://arxiv.org/abs/2110.05304)，论文 PDF；[作者机构出版记录](https://is.mpg.de/ei/de/publications/makansietal21) | 摘要、引言、归因问题与 ICLR 2022 元数据；不是穷尽附录复核 |
| CausalAgents | [arXiv:2207.03586](https://arxiv.org/abs/2207.03586)，作者／Waymo 主源页面 | 摘要与删除扰动的定义；未复现数据标签或其评估结果 |
| Super Agents and Confounders | [arXiv HTML v2](https://arxiv.org/html/2604.03463v2)，[版本记录](https://arxiv.org/abs/2604.03463) | 先看到 v1，再转读 v2 的摘要、引言、方法、插入测试、模型一致性、部分结果和表注；核查 2026-10-22 修订。未做 v1→v2 全文 diff 或复现 |
| Identifying Driver Interactions via Conditional Behavior Prediction | [arXiv HTML v2](https://arxiv.org/html/2104.09959v2)，[作者／版本记录](https://arxiv.org/abs/2104.09959) | 先读 v1 方法和选择段，后核 v2 对应段；特别核实不使用真实未来的互信息选择、top-N 与距离比较 |
| ASPILin | [arXiv HTML v3](https://arxiv.org/html/2405.13152v3) | 摘要、引言、方法结构与 selection 定位；只支持已有物理／agent 选择方法，不评价复现效果 |
| Sim-to-Real Causal Transfer | [arXiv HTML v2](https://arxiv.org/html/2312.04540v2) | 摘要、因果／删除协议限制、AutoBots 和模拟／学习方法相关段；用于划清模型输入干预与真实世界反事实 |

此外曾发现／浏览公开候选如《Human Trajectory Prediction via Counterfactual Analysis》、PLMT-Net 等；它们未成为本稿不可缺少的主源证据。本文没有使用未来于执行日期的材料，也没有声称覆盖所有发表和未发表工作。

**重要不确定性：** 主源读取足以确定“有害 agent”和“比距离更好的历史可用选择”已有先例，但不等于完成对所提三臂组合的穷尽新颖性检索。最终 novelty 状态仍是 unresolved。

## 4. 实际行为与未执行事项

### 已完成

- 读取唯一 seed 与允许的公开 skill 文本。
- 通过通用查询查阅公开主源，对强近邻碰撞进行收窄。
- 撰写 `IDEA_PROPOSAL.md`：候选取舍、三臂机制、实现路径、历史策略、先验差异、证伪／不确定结果、资源公式与缺失事实。
- 撰写本 provenance；进行作者侧术语／主张边界检查；计算输入与输出 SHA-256。

### 没有执行

- 真实数据读取、私有数据上传、训练、推理、确认集检查、实验或 toy 实验。
- 占用生产服务器、查看进程、调度 GPU、安装依赖、改生产代码或触碰检查点。
- ResearchStudio 源码执行、外部 LLM 评审、API 密钥配置或完整 pipeline。
- 阅读本项目当前详细计划并据其反向拟合提案。

未发生需要绕过的权限拒绝。本次的明确执行边界是授权范围限制，并非工具报错；没有尝试绕过。

## 5. 输出冻结与后续比较约束

- 提案：`generated_idea/IDEA_PROPOSAL.md`。
- 来源记录：`generated_idea/GENERATION_PROVENANCE.md`。
- 输出校验表：`generated_idea/SHA256SUMS`，只列本次生成的两份 Markdown；不读取或覆盖项目根已有总 manifest。
- 完成后对上述三个文件设只读权限，并在父代理接收提案前返回哈希。只读权限不是不可变存储；**内容身份以 SHA-256 为准**。
- 之后与现有设计的比较应另写文件，不回填这两份冻结文本。如果出现必要勘误，另建版本并记录理由与新哈希，不悄悄覆盖 v1。
- 此目录只含本次原创生成文档与校验值，不复制 ResearchStudio source scripts／完整 source files，不将公开源码塞入结果归档。

**最终界限：这是研究设计建议，不是研究发现、独立专家意见、真实审稿结果或 skill 的效果证明。**
