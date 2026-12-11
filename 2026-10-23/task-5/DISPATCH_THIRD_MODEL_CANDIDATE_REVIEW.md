# 第三个预测模型的候选核查
Tier 1 - 权重来源或任务错配会误导下一轮选择，先用一手材料核实。[C01][C02]
Action: none

CL635 active / v4。承接 CL638/642，目标是为 AutoBot 留出揭盲前的第三模型选择提出一个明确建议与理由。当前只做可行性核查，候选锁定和昂贵实验另裁。首读 C01、C02 全文和 C03，不沿文件中提到的保护路径探索。本地读取限于上述材料及 C04；外部只查公开论文、作者仓库、模型卡、发布说明、权重元数据及官方许可证。不要将内部文本发送给外部服务。无实验室服务器操作、付费 API、训练、权重下载、正式数据或留出访问；本轮不测新结果。[C01][C02][C03][C04]

优先查清 NDPNet 具体公开 checkpoint 是否用 WOMD 训练，区分论文所用数据、代码支持的数据和该权重自身来源。逐个核实既有短名单中实际值得考虑的候选：可获得的权重身份/版本、代码与权重许可、目标对象/坐标/历史/模态/周围对象槽位与任务适配、评价单位、是否需要重训或改变比较问题。必要时给一项替代，不重新铺开调查。每个决定性判断记录一手 URL、查证日期和可定位段落，区分已核、推断和未知。明确首选、成立条件、成本性质、足以改变推荐的最小证据；若候选都不满足，直接写出理由。[C01][C02]

新建 THIRD_MODEL_CANDIDATE_REVIEW_20261125.md，正文给决策摘要、候选对照及证据；文末按当前纪律加本地 claims，公开证据用可重访链接及定位。用现行文档门禁核引用，交回路径、SHA、回执和剩余关键未知项。只向本会话用户汇报，避免工作细节进入统筹上下文。[C01][C02][C03][C04]

```claims
C01 | sha | cl639_cl638_survey_gate/FACTS_CL638_FOR_STAGED_DISCUSSION_r2.md | f7ad71d48605b5ffea3ac4fb40b9d670b345c341bed4980c72f9a2b99b3ba3d1
C02 | sha | cl642_cl638_fable_r2_recovery/FACTS_CL638_ADDENDUM_FABLE_r2.md | f08b3b11b08d4947b528eaf237f7560c1fb332f6b858115d57967da3a4f2d26f
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl635_skills_release_active/ENVIRONMENT.md | 436ba76f569da16f8abee9f131e26aa4ca2516977e27e06d9ab05dad26da9d5f
```
