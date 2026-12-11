# a0b02 batch-extract 工程验收报告 v1

结论：`A_INPUT_ONLY_FULL_CHAIN_ENGINEERING_ACCEPTED_LOCAL_ONLY`，22/22 父日志完成。本报告不登记 gate 的 batch-extract result，不授权 loader，也不是科学结论。

## 固定验收

- 固定 validator：`validate_a_batch_acceptance_v2.py`，SHA `021038d4a788b1a656f7ef2757f93dc8da13a86d64c94c708b6cca48f5f1eeb2`；退出码 `0`。
- 验收 spec / result SHA：`928c8aba8ceb809d985d52ab98dc8981b1cfd294574c9c040e2c74d07e9944a4` / `e07a8c18ebee8782a978fc52de9eef675b439078b9776f7a1f567ed61349f5d0`。
- batch summary SHA：`b822b7e0c0823e78a4780733c15e37f015196cf773c79a5532d3ca4eaabf66da`；状态为 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，无未关闭父日志。
- A 账本由 revision 46（SHA `43b876...df58`）推进至 revision 90（SHA `3794ba2f2f69a63cfabe7d5270467c9fea6b7ebdea74694fdc721fd889e46d58`）。

## 数量与资源工程量

- 总记录 `6,424`，正式排除 `1,714`，提取器网格 `8,138`；逐父日志和总计均满足 `records + exclusions = extractor_grid_count`。
- 22 个父日志 inputs-only 均为 true，targets 均缺席；未打开数值数组，未运行 loader。
- 最大 RSS `1,058,980 KiB`；单父日志最大 read/rchar/output 上限比例分别为 `0.302789 / 0.219326 / 0.676576`，均未超限。
- 22 个父日志共保存 `44` 个门禁样本。首条 SSH `15:08:02.767517` 启动，末条 `15:49:05.160349` 返回；单父日志 GNU wall 合计 `410.79 s`，另有固定冷却和门禁采样。

## A 接触边界与披露

- `A_future_read=false` 的固定含义仅是：未读取未来坐标、朝向、物体数据或 targets；它不表示没有读取未来 lidar / ego-pose 时间戳元数据。
- 验收器确认所有父日志 `future_validity=UNCHECKED_A_INPUT_ONLY`、只有 inputs manifest、没有 targets manifest/targets 目录证据。
- 方法披露继续有效：timeline/anchor 构造读取未来帧的 lidar/ego-pose 时间戳元数据；跨分片冲突和非整数时间戳可中止父日志；缺 ego_pose 行会让对应帧从 timeline 消失。
- “无 targets”的证据边界是 extractor v5 的 A 分支、新输出根、回执只列 inputs，以及固定验收器的链式核对；回执本身不枚举远端目录。

## 限制

- 数值数组未检查，结果不授权 loader，不构成科学分析。
- batch-extract 的 gate result 按用户要求暂不登记；占用窗口保持不释放。
