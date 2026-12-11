# data_size_learning_curve_v1 流式备份状态

- 远端源：`root@connect.bjb1.seetacloud.com:48329:/root/autodl-tmp/data_size_learning_curve_v1`，只读；盘点为 `919,861,338` bytes、`30,431` files、0 symlinks。
- 已尝试由远端 `tar -cf -` 直接经 SSH 输出到本机文件；远端没有生成归档、没有写源目录，也未使用 GPU。
- 32 MiB 上限探测在约 39 秒后仅收到 `2,490,368` bytes，执行环境终止该探测；该文件是不完整探测片段，不是备份。
- 随后的 1 MiB 有界探测完整结束：`1,048,576` bytes / `9.771 s` = `0.102 MiB/s`。以该实测速率传输源逻辑字节约需 2.39 小时，未计 tar 尾部、网络波动、解包和逐文件哈希。
- 因而 tar 流没有相对先前约 `0.13 MB/s` 的逐文件试验产生数量级改善，未启动不可续传的完整单流。当前 partial staging 仍不属于 verified backup。
- 当前分析所需完整 swap cache 已在本机独立存在且 1,866/1,866 size+SHA 通过；`h_run_v1` 小目录也已完成 225/225 manifest payload 校验。大目录的**完整备份仍未完成**。

若用户仍要求完整抢救，建议下一次在可保持约三小时连接的时段，以顶层子树为确定性分段（`data/feature_index/evaluation/results`）分别流式传输至唯一 staging 文件，并对每段完成后安全列 tar 路径、拒绝绝对路径/`..`、限定目标根后解包和哈希。这样可在子树边界续作；单一 stdout tar 流本身不能从中断字节安全续传。
