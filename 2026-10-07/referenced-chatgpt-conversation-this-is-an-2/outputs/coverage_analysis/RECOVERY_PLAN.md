# 原始 U 的恢复检查与可审批重跑

更新：用户已授权，原配置复跑与完整分析均已完成，50/50 fold gates通过；原始记录位于`/root/autodl-tmp/coverage_multiseed_v3_recovery_v1/rows.json`。下文是复跑前的审批方案，不能当作当前运行状态。不要重复启动既有复跑目录。

再次检查服务器研究目录内的 3938 个候选结果/模型文件：仅发现 v3 summary；未发现可匹配本轮的 raw rows 或 v3 selector checkpoint，原 v3 进程已退出。原脚本也没有保存这些对象的调用。现有旧 selector/motion checkpoint 不可冒充本轮权重。

已准备 `run_coverage_multiseed_v3_capture.py`，**尚未上传或执行**。启动需要用户明确允许重跑原 selector 实验，因为前面的限制是“不训练模型”。

重跑范围：原 BASE/COVERAGE × 5 seeds × 5 folds × 100 updates。原网络、loss、features、训练循环、随机种子、归一化与评估决策逻辑保持不变；SkillFormer、motion predictor 与下游全部冻结。

新增保存：每 fold raw rows、汇总 rows、selector checkpoint 与 coverage normalization、逐场景 action scores、swapped/selected action index。每 fold 对照原日志均值（容差 2e−6 m）做复现检查，失败立即停止并保留记录。

全部新输出位于 `/root/autodl-tmp/coverage_multiseed_v3_recovery_v1`，拒绝覆盖已有目录，不改写原日志/summary。保留来源指纹与复现状态。即使 gate 通过，这些也应标记为“原配置重复运行”，不能冒称已恢复历史内存记录。

若批准并通过复现 gate，再使用 `analyze_coverage.py --rows .../rows.json --reference-summary /root/autodl-tmp/coverage_multiseed_v3_summary.json` 运行全部诊断，首先回答 oracle headroom 是否与实际 ΔU 集中于同一批 scenes；在这之前不设计或训练 headroom-aware/gated selector。
