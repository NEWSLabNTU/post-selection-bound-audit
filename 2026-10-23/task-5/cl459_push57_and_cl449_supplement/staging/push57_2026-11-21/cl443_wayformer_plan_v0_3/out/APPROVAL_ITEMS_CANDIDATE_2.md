# Wayformer nuPlan 冻结候选第二稿批准事项

负责人批准第二稿确切字节时，依计划第 325 行一并采纳下列六项。来源代号沿用计划，另引的跨模型族复审为 `cl457_plan_candidate_gate/CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md`。

1. **Wayformer 的 7b。** 以保留的历史普查及留出分层准备办理放行，不要求暴露重训、安慰剂或 T3。AutoBot 的放行仍依原回执。（计划第 253、329、341 行；Late:26；R:294）
2. **nuPlan 噪声范围。** 三颗正式 checkpoint 均做 N1、N1b 各四幅，N2 两幅、方案 C、全部零幅核对及正幅封存。（计划第 257 行；Late:27）
3. **训练 H5 并存。** 允许 Wayformer 在 243 提前建缓存并与 AutoBot 重训 H5 并存。仅调整缓存时序，沿用原采样规则和空间限制。（计划第 326 行；Late:28）
4. **CL137 写回。** 仅用种子 2（20261007）比较已绑定测速名单上的全部替换；置换与改批检查仍对每颗末轮 checkpoint 执行。（计划第 72 行；WFReview:202）
5. **安慰剂排除。** 正式种子安慰剂可用三颗常规 checkpoint 计算。依本计划只复现历史普查和留出暴露分层的范围，将其排除。（计划第 227、242 行；Late:12,19；X:46,54,163–167；跨模型族复审:65）
6. **P_diff 中断披露。** 发生中断时按实际系统 s 和中断启动次数 k 填写已列入签署表的披露句。“One P_diff fit per system was completed, sealed and used (fixed seed, 3,000 steps, no search). For system s, k launches were interrupted and restarted from step 0 under a ruling timestamped before the first launch; no output of an interrupted launch was read or kept.”（计划第 367、369、503 行；R0049:11,17,30）
