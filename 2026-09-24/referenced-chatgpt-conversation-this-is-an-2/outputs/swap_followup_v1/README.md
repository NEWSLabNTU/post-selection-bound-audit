# 固定预算替换的两个补充诊断

日期：2026-10-03。CPU-only；只读完整结果矩阵，不加载模型、不训练。

- `DESIGN.md`：目的、完整公式、协议、结果口径和解释边界。
- `RUNBOOK.md`：服务器执行、旧本地面板执行、查看、下载步骤。
- `RETRAINING_DESIGN.md`：可选受控seed重训与数据适应设计，以及启动前实际缺项。
- `tests/`：统计定义、退化域、token对齐、输入篡改及输出隔离测试。

主命令：

```bash
python -m swap_followup_v1 confirmation --workspace /root/autodl-tmp/confirmation_workspace_v1 --output /root/autodl-tmp/swap_followup_new100_v1
```

已在研究者上传的完整确认结果包上核验并运行；原主结果8个指标的均值和区间复现。仅有原summary/CSV时不能运行完整矩阵诊断。旧面板需要原P1/P2完整矩阵，其结果不捏造。

本分析是看过确认结果后的补充探索。组件协方差可分解Pearson；不能分解Spearman。配对残差不是因果交互。CI跨零不代表效应为零。不要据此自动决定论文或selector方向。
