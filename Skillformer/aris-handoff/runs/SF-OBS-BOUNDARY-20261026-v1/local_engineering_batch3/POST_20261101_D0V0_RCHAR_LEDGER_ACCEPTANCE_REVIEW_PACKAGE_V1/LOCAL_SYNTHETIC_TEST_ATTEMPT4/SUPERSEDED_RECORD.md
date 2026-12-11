# Attempt 4 后续状态

Attempt 4 本身完整运行并 PASS，但其后在同一轮送审前硬化中，验收器改为：从混合
角色的固定 timeline 文件中只验证本批 D0/V0 父日志的 timeline body；对其他角色
只看 `recording_id`，不验证或保留其 body。因被测代码 SHA 已变化，Attempt 4 不能
作为最终版本的测试证据，但原目录、summary 和全部输出保留。最终版本使用新的
Attempt 5；这不是重试真实动作，也没有服务器或真实数据读取。
