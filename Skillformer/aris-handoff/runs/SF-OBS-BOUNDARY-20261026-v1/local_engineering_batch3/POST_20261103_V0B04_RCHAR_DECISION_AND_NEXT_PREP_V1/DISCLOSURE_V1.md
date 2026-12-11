# v0b04 工程披露与下一批边界

1. `2021.07.22.17.54.22_veh-17` 的直接停止触发器为 rchar 超限约 0.11%。用户决定按资源保护阈值问题处理，不认定为数据或代码问题。
2. supervisor receipt 同时记录 `leader final measurement failed: PermissionError: [Errno 13] Permission denied`，使 `final_measurement_complete=false`。该计量异常永久披露，不从历史证据删除。
3. 只读回传 runner v2 写入 `READBACK_V2_ATTEMPT1`，gate v2 继承检查 `READBACK_ATTEMPT1`。首次 close 因此拒绝；在读取证据前，同父目录原子改名完整证据目录，文件字节未改，随后原 gate close 成功。用户决定把它记为工具 bug，当前不修。
4. 原失败 attempt 与 `FAILED_PRESERVED` 状态保留。下一次必须是新 attempt，不覆盖、不清理、不静默重试。
5. rchar ×1.1 只作用于剩余 V0 的资源保护上限。物理读上限、I/O PSI 门槛、提取规则、角色、协议、统计方法均不变。
6. 今晚不连接服务器；在新工具完成版本化测试和 Claude 复审、用户提供时间窗口并另行批准前，不生成可执行 bundle、不初始化 policy 条目。

