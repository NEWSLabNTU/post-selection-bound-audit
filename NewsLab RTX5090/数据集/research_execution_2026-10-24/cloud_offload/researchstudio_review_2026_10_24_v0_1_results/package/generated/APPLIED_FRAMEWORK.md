# ResearchStudio 既有方案审阅的使用方式与来源

2026-10-24 UTC。**本文件仅记录已知完整方案的补充评议分支，不是隔离上下文的 idea 生成结果，也不是独立证据。** 此分支是受限的提示框架应用，不是运行微软托管服务，也不是完成 IdeaSpark 官方流水线。分析由当前云端助手完成，写作子任务明确请求 xhigh 推理；没有把内容发送给另一个外部模型服务。结论依赖同一份脱敏研究简报，不构成前次 supervisor 意见的独立实证佐证。用户后来要求的隔离 idea 生成与比较由另一个分支处理，本分支未向其传递分析结论。

## 核实到的版本

- 主仓库：[microsoft/ResearchStudio](https://github.com/microsoft/ResearchStudio)。GitHub `main` 读取和提交检索一致指向 `063f10088af49909e1a4a7ea8d29efe19633f34e`，提交时间 2026-09-21 17:18:54 UTC。
- 云端快照只含 20 个相关文本文件，共 224,289 bytes；逐文件 Git blob SHA1 均与 GitHub 返回值一致，另计算了 SHA256。完整树元数据为 409 条、未截断，未发现 `.github/workflows/` 路径；这不代表上游科学工作流经过测试。
- 上游为 [MIT 许可](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/LICENSE)，许可原文的署名为 `Copyright (c) 2026 Happy`，未擅改为 Microsoft。

## 实际采用什么

所有路径以下面固定提交为准，源码仅保留在云端 `repo_snapshot/`。

| 来源 | 采用的部分 | 本次明确不采用的部分 |
|---|---|---|
| [IdeaSpark SKILL](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/SKILL.md) | 允许经验诊断作为贡献中心，不强制增加机制或模式组合；区分研究提案与已验证结果 | 重新诊断新选题、生成新方法、自动修订现有注册 |
| [Scoop-Check](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/scoop_check/SKILL.md) | 按问题设定、操作机制、关键认识和应用域对照，最终写出具体差异 | 四轴计数式 novelty 等级；尤其不采用“没找到文献＝最高新颖性”，证据不足写未解决 |
| [Controlled diagnostic design](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/references/ideation-patterns/controlled_diagnostic_design.md) | 检查竞争解释、比较条件和结论范围是否对应 | 不照搬因果隔离用语，不把压紧删除效应叫纯信息贡献，不增加新的控制实验 |
| [Critique](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/references/system-prompts/critique.txt) | 异议必须指向具体主张、文献冲突或可检验缺口 | 不因抽象拒稿模式直接否定研究，不输出接收概率 |
| [Implementability audit](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/references/system-prompts/implementability_audit.txt) | 输入—操作—输出—证据对应；区分原文遗漏、实现选项和核心未定义对象 | 没有执行要求中的小实例、负控或 dry run，因此不得称官方实现审计通过 |
| [Technical review](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/references/system-prompts/technical_review.txt) | 防止解释中偷换支持域、指标、假设及 oracle 语义 | 不运行修补回路或验证器，不出具正式 gate PASS |

这是对固定项目的有限改用。官方全流程还包括真实检索、隔离的模型阶段、带版本摘要的请求与回执、修订和验证；本轮没有这些完成凭据，不能冒称端到端运行成功。[上游流程说明](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/references/quality-flow.md)

## 拒稿经验到底来自哪里

**应理解为以公开材料为基础的模型归纳，不是本项目收到过的真实审稿意见。** 作者报告语料含 1,947 篇论文，最初 716 篇含解析审稿；后续恢复后审稿证据覆盖率为 83%。未恢复的审稿相关字段被列为低证据辅助项；卡片由模型根据可用材料生成，运行版 lessons 有意去掉逐篇引用。作者也承认评价是自动评审，且纯测量贡献在其方法深度评分中先天不占优势。这些均是作者报告，未由本轮复现。[论文 §§3.2、6.1、15](https://arxiv.org/html/2607.04439v1)

在本轮固定版本完整文件树中，未发现论文所说用于解析 paper_id 的 `data/dataset/all_records_full.json`；所用诊断卡片也没有逐条对应的 review URL。因此我们不能验证某一风险确实造成某篇论文被拒，不能将风险表写成历史拒稿事实。需要验证这种具体主张时，缺的是对应公开原始审稿记录，而不是更多模型推理。

另一个版本差异很重要：当前 `SKILL.md` 和 `critique.txt` 已说明 Reject-lesson、recipe 与 anti-pattern 审计门槛退休，依据是上游报告的 29 次审计中它们没有独立改变 verdict。本轮既不复现这个统计，也不沿用旧论文流程中这些已退役门槛。卡片仍可提供提醒，但不能作为项目生死判据。

## 对前次评议增加了什么

前次已指出本项目属于经验审计、恒等式不构成新方法、科学贡献仍待结果。本轮不把这三条重新包装成第二位导师的认同，而交付两个更具体的工作对象：

1. `RESEARCHSTUDIO_FEEDBACK.md`：限定与近邻文献的差异，并把三个**假设性**拒稿风险各自绑定到主张和最小回应。
2. `CLAIM_EVIDENCE_PATH.md`：区分 U、F、F_excess 各自排除什么解释、不能排除什么解释，再映射到已经存在的实施步骤和验收阶段。没有新增实验臂、检验族或模型。

输入采用 `inputs/REVIEW_SCOPE.md` 的更新：batch 3 已过、原控制器继续 batch 4，但科学结果仍未产生；终点的科学优先级应在选择前确定，精度选择仍是待明确候选，不视作数据独立或已冻结规则。这些是输入提供的状态，非本轮访问服务器核查。

文献事实主要复用 `inputs/CLAIM_NOVELTY_UPDATE.md` 和 `SOURCES.json` 的既有核验；本轮额外只重新查看 SSI v1 §5、Super Agents v2 §§III-A 和 V-A、YMWA 附录 B 第13页的公开原文，核对最相关的动作域差异。没有开展新的穷尽式检索。未找到完整同构组合不等于证明不存在。

## 采用文件的 SHA256

这些摘要只用于来源复核，不是科学有效性认证。

| 固定提交下的文件 | SHA256 |
|---|---|
| `ResearchStudio-Idea/skills/idea_spark/SKILL.md` | `faac4554739140da5acae879ac570cc31386a4282f671ba6d99a392d66f9f951` |
| `ResearchStudio-Idea/skills/scoop_check/SKILL.md` | `a6bc30399f1815028b7e5c454218df468a7443bf9a8eca63b84d66f6b8d1d80f` |
| `ResearchStudio-Idea/skills/idea_spark/references/ideation-patterns/controlled_diagnostic_design.md` | `6eb00c3e1536238e9e7120479a156b73fcf649c8b20b7615069a463225dbf7c5` |
| `ResearchStudio-Idea/skills/idea_spark/references/system-prompts/critique.txt` | `920989f7902adc7dfd92c946ede5bb21b8e4ff248d6d0f13ae2a205935997fd2` |
| `ResearchStudio-Idea/skills/idea_spark/references/system-prompts/implementability_audit.txt` | `521871e5323b24694fbf6c2bd6bc5d090e3b9b596dbb8260dcd1ce8fca1b06f6` |
| `ResearchStudio-Idea/skills/idea_spark/references/system-prompts/technical_review.txt` | `8446401ff4ea4ea6b3f486c4e221b9de3c323451e3afd779459cd096b7b5bc8a` |

完整 20 文件快照清单的 SHA256 为 `cd17a307906566c7fcce4a79aaece21c020a86bf5062b3cde348c82fe05013c3`。正式交付包可包含该清单的路径、URL 和摘要，但**不得包含上游源码或提示全文**。

## 执行与存储边界

仅下载公开小型文本、读取脱敏输入、人工文本推理并写普通报告。未安装技能或依赖，未执行上游脚本或科学计算，未读取凭据、调用外部模型 API、上传私人输入、访问 PC/服务器/确认集，也未修改运行任务或注册。官方完整运行的依赖和 API 配置不属于本次需求。源码留云端；日后本地归档仅限脱敏输入、生成反馈和来源元数据。
