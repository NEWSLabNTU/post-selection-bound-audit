# Skillformer ResearchStudio 研究提案结果包

本包是基于公开 Skillformer 项目、应用固定版本 ResearchStudio Idea Spark **提示框架**生成的独立研究提案。不是官方程序完整运行结果；未进行训练或实验验证。

## 阅读入口

- `generated/RESEARCH_PROPOSAL.zh.md`：完整中文方案，包含创新点、具体实现路径、公开先行研究差异和证伪计划。
- `generated/idea.std.zh.md`：中文通俗卡片。
- `generated/idea.std.en.md`：英文通俗卡片。
- `generated/idea.detail.en.md`：英文技术卡片。
- `provenance/METHOD_AND_LIMITATIONS.zh.md`：模型、框架版本、实际执行方式和未验证事项。

## 输入与可追溯记录

`inputs/` 保存本次请求的去敏摘要、按固定源码核对的项目简报、文献依据和输入源文件清单。`provenance/` 保存公开来源、模型阶段记录和哈希。

项目简报中提及的 `work/code_evidence.json` 是云端工作路径；本结果包中的对应副本为 `provenance/CODE_EVIDENCE.json`。阶段记录中的 `work/` 与 `repo_snapshot/` 也指云端材料，不代表这些源文件已拷到本机。

源仓库、模型权重、数据集、私有配置、ResearchStudio 技能源码和内部构建文件**不在本结果包中**。未读取或比较用户其他科研项目。

## 完整性核验

`SHA256SUMS` 列出除自身以外全部交付文件的 SHA256。外层归档另有 SHA256，由云端与本机拷贝核验。哈希仅证明文件一致性，不证明研究新颖性或实验效果。
