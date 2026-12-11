# v0b02 PARTIAL_CUTOFF 登记器 Claude 复审请求 v1

请判定 `PASS` 或 `BLOCK`。这是二级工具复审，不授权服务器动作。

审查范围：

1. `record_partial_cutoff_result_v1.py` 是否只在 gate v10 已全锁、attempt 等待结果、summary 为干净 cutoff stop 时登记；
2. 是否充分绑定固定 validator v4 结果、summary SHA、plan、role、batch、accepted prefix 与 remaining suffix；
3. 是否不会把部分完成冒充全批 PASS，且 `PARTIAL_PASS` 语义忠实于用户“已启动父日志全部通过则按部分完成登记”的决定；
4. keyed policy 更新是否只改目标条目、保持全部开关关闭；失败是否 fail-closed；
5. 正负例是否走真实工具入口和真实 policy 副本，真实 policy 是否未修改；
6. 是否存在绕过复审、连接服务器、读取数组、释放 hold、重试或清理的路径。

请记录审查者身份、模型家族、会话是否 fresh，blocking 与 non-blocking 分开。若 PASS，才可用该工具对当前 v0b02 attempt 做一次本地登记，随后按用户既有决定释放 hold。
