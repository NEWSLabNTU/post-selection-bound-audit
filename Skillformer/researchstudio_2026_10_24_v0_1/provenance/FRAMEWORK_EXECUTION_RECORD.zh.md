# 本次框架内容阶段记录

本页只记录实际执行范围，不评判研究结果。

| 内容阶段 | 本次实际执行 | 版本记录 |
|---|---|---|
| 输入与来源 | 限量读取固定公开提交；整理代码事实和文献方法依据 | `SOURCE_INPUT_MANIFEST.json`、`CODE_EVIDENCE.json`、`LITERATURE_SOURCES.json` |
| Phase 1 瓶颈识别 | 独立模型上下文；路由为 proceed；用户算力未知 | 阶段输入和输出 SHA256 |
| Phase 2 选择与生成 | 同一独立作者上下文；生成一个候选；读取选中模式与子模式全文 | 阶段输入和输出 SHA256、`ADDITIONAL_FRAMEWORK_SOURCES.json` |
| 候选技术检查 | 独立上下文合并结构和实现性检查；仅做固定合成数组算术，不运行模型 | `TECHNICAL_CHECK.json` |
| 近邻碰撞与批评 | 另一个独立上下文；真实公开来源定向检索；一次停止 | `COLLISION_SOURCES.json`、`NOVELTY_CHECK.json` |
| 有界修改与展开 | 作者只作一次定向修订；技术和通俗展开同源；保留未解决事项 | `FINAL_CANDIDATE.json`、`REVISION_RECORD.json`、`FINAL_AUTHOR_STATUS.json` |
| 最终源文一致性 | 有限核对修订记录与四份卡片，不重新评审新颖性或科学有效性 | `FINAL_CONSISTENCY_REVIEW.json` |
| 单处展示校正 | 原作者将中文一项终止条件的解释范围对齐冻结候选；只改中文分组，不改科研方案；精确替换与保护文件哈希复核 | `PLAIN_ALIGNMENT_RECORD.json`、`FINAL_CONSISTENCY_FOLLOWUP.json` |
| 归档检查 | 交付文件齐全、JSON 可解析、无源仓库与执行文件、去敏模式扫描、SHA256 与 ZIP 回读核验 | `PACKAGING_CHECK.json`、包内 `SHA256SUMS`、外层 ZIP SHA256 |

表内文件均在本包 `provenance/`，其中 `SOURCE_INPUT_MANIFEST.json` 位于 `inputs/`。`STAGE_FINGERPRINTS.json` 记录云端阶段的确切输入输出哈希；这些是本地内容指纹，不是官方 receipt。

没有运行官方上游调度器、检索脚本、质量记录器或确定性科学验证器。没有训练或评估模型。没有进行第二轮选题、换题、大规模补充综述或其他用户项目比较。最终科学状态以作者记录中的未验证提案边界为准；归档校验通过不改变这一状态。
