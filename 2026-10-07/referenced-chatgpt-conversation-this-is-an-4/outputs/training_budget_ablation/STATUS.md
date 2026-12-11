# 当前状态

2026-10-09。CPU-only training-budget ablation已完成：30条连续1000-update轨迹，150个checkpoints；原学习率固定，不添加schedule、tail weighting或架构/feature变更。三worker分别运行原三seeds，每worker4threads。

训练进程在各checkpoint保存train/OOF scores和decision，OOF labels不参与训练、stopping或checkpoint selection。独立report和audit已通过：30个100-update权重与3000份scene scores逐位复现，两个原1000-step probes也逐位复现；optimizer/RNG与loss-trace连续性均通过。

科学图将提供嵌入Plotly的离线HTML和可重建figure JSON。浏览器安全检查拒绝了本地地址预览，原因是该访问未获许可；不通过其他浏览器方式绕过，因此不宣称做过浏览器视觉核验。数值和figure trace数据仍会独立核验。

完整指标、学习曲线、150份training state与scene scores保留在results。以实验结果.md和results/audit/final_protocol_audit.json为准。

研究判断：WF训练内100→1000显著改善，但OOF改善CI跨零且主要集中于预定极端scene；other99平均收益未上升，train–OOF gap扩大。SF终点与100近似、250/500后回落；没有按OOF选择任何checkpoint。当前应优先研究泛化/top-action可靠性，而不是继续盲增训练预算或宣布通用成功。
