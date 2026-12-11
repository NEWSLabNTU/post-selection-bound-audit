# v1.1 修订包阅读入口

日期：2026-10-21（Asia/Shanghai）
状态：待审，不是服务器执行授权。

建议按以下顺序阅读：

1. REVISION_REASONING_V1_1.md：问题、推理链和对上次审计的纠正。
2. REVISION_DECISIONS_V1_1.md：沿用、已同意方向和新增待审细节。
3. EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_1.md：完整研究协议修订稿。
4. 数据集/nuplan_v2_selective_extraction/EXECUTOR_PROMPT_NUPLAN_V2_SELECTIVE_EXTRACTION_V1_1.md：仅选择性解压的执行稿。

旧研究v1、执行v1和split_registration_v2均保持原文件与原哈希。未来批准v1.1时应另外记录批准消息及版本哈希，不改写旧批准历史。本轮不能把待审稿称作已经冻结。

独立只读脚本review_validation_v1_1.ps1输出REVIEW_VALIDATION_V1_1.json，100项文件、目录元数据与机械规则检查通过。验证不包括服务器当前资源、ZIP当前内容、转换可行性或统计推断方法有效性。

关键未完成项是研究协议第7.3节STAT-INFERENCE：确认性p值和区间如何处理交叉拟合共享训练数据依赖，必须在训练前完成。这不使v2名单失效，也不自动阻止另行获批的纯字节解压。实际服务器执行仍需用户明确下令。

两个目录分别保存自己的REVIEW_MANIFEST_V1_1.json及REVIEW_SHA256SUMS_V1_1.txt，复制时放入不同命名空间。研究manifest不引用提取manifest；提取manifest单向绑定研究manifest，避免自引用哈希循环。
