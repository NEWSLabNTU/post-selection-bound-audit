# 两台服务器原始结果检索

更新：本检索记录描述复跑之前未找到历史rows的情况。用户随后批准在bjb2:52950重复原实验，现已保存新复跑rows并完成全部分析。新记录不等于找回历史rows。

日期：2026-10-07。仅执行读取与检索，没有训练或运行原实验主程序。

## 第二台（bjb2，端口52950）

此前已确认有 `run_coverage_multiseed_v3.py`、本轮日志和 summary。原脚本保存的 `out` 不含 `rows`，也没有保存本轮 checkpoint。现有旧 held-out 分数不可替代 BCE2RankNet BASE/COVERAGE 多seed结果。

## 第一台（bjb1，端口48329）

本轮新增核查：

- 检索 `/root` 下研究代码、结果、日志、notebook、模型文件等共 14155 个相关文件（排除环境、数据库、依赖缓存、凭证目录等）。未找到文件名或结果内容对应 Coverage multiseed v3 的记录。
- 检查 9828 个 NPZ 的列名/数组名，没有 `U` 或同时含 seed 与 scene/variant 的结果候选；没有发现其他 pickle/parquet/HDF5 结果候选。
- 现有 checkpoint 为 SkillFormer、motion、旧 history/cv/skill/context_skill。未发现本轮 BASE/COVERAGE × seeds20261006–20261010 的对应模型。
- 研究目录现有 `tables/selection_per_scene.csv` 确实有逐场景 U，但属于 history、CV、skill、context_skill；协议为 seed20261005、selector widths184→32→16→1。它不对应本轮模型/seed，因此未用于补造本轮 paired结果。
- 检查根研究目录22个压缩归档的成员名称；可读取的21个归档没有 Coverage/multiseed 对应成员。一个9月25日的旧传输归档不完整，无法完整读取；未把它的情况描述为“已完整检索”。

在上述研究目录及可读取备份范围内，两台均未找到本轮原始 rows 或可用于重放本轮决策的模型/分数。摘要和 oracle gains 本身不足以反推 selector 的逐场景选择。

## 后续决策

如果没有另外的人工备份，取得同口径 rows 需要重复原 BASE/COVERAGE 的5 seeds×5 folds实验（会再次训练原selector，50次fit；下游继续冻结），并保存逐场景 U、swapped、action_index、score 和 checkpoint。

这将是**原实验的复跑记录**，不能声称找回了历史 rows。应先做 reproduction gate，再检验每fold结果与原日志的一致性；即使汇总一致，也不能证明每个历史场景决策逐值一致。当前未启动复跑，因为此前任务限定先离线分析、不训练。
