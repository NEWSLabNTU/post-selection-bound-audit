# calib04 暂缓记录：rchar 风险

日期：2026-11-01。状态：`DEFERRED_UNEXECUTED_ALL_EXISTING_FILES_AND_LOCKED_POLICY_ENTRY_PRESERVED`。

用户决定 calib04 暂不执行：保留全部文件和 `scaleout_batch_calib04` 锁定条目，不批准、不删除。原因是当前 rchar 上限

`4 × (shard_bytes + map_bytes) + 512 MiB`

没有记录数项。基于 4 个已跑父日志的三个粗略线性模型，calib04 的 rchar 约为上限的 `0.94–1.18`；触发上限会失败关闭。四点误差很大，不能把该区间写成结论。

本地复核见同级 `executor_scripts_claude/RCHAR_PROJECTION_LOCAL_SELF_CHECK_20261101.md`。该复核确认保存输出和算术可复现，但也确认样本数、外推、A 记录代理和留一误差限制。calib04 没有动作批准，没有服务器连接；现有 plan、请求、产物和 policy 条目均保留。

