# 裁定记录：WOMD 训练目标按冻结版执行（走 trajectory_filter 分支）（2026-11-15 13:10）

- 依据：CL208 定位报告 `cl208_womd_train_full_data\REPORT_CL208.md`（25321e819537fae3ff96ca879bb7188e867ecc9b40b087673b7f8fa55f21a574）：(1) 两次处理的差异来自 `base_dataset.py:334–335` 的 `list(set(sample_list))` 与未固定的 `PYTHONHASHSEED`，按身份对齐后全部数值逐字节相同；(2) WOMD 转换后的元数据带非空 `tracks_to_predict`，原生代码（`base_dataset.py:324–335`）因此不调用 `trajectory_filter`，CL206 的目标实际是官方 `tracks_to_predict`，与冻结版登记稿第 0、2.1 节不符。
- 审查方 13:0x 给出方案甲（处理前去掉 `tracks_to_predict`，走 nuPlan 所走的 `trajectory_filter` 分支，科学定义不变）与方案乙（改用官方目标并修改登记稿），建议甲。
- 用户 13:10 原话：「甲」
- 据此：采用方案甲；固定 `PYTHONHASHSEED=0`；确定性核对改为同一设置下处理两次逐字节一致；CL206 的样本数与外推作废，用新设置重测。以上写入冻结版的补充说明 01。
