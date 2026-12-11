# calib08 GPU 状态请求 v2：本机启动前拒绝报告

结论：`NOT_RUN_LOCAL_BINDING_REFUSAL`。

获批的固定 runner 只启动一次，但在本机 policy 字节绑定检查中退出 1；没有创建动作证据
目录、没有启动 SSH、没有连接服务器，也没有运行 `nvidia-smi`。因此本报告不含 GPU 状态，
不登记工程 PASS。

拒绝原因为版本绑定不一致：

- 用户批准并由 policy 绑定的是请求 v2，SHA
  `fc4d360c1562fd58ada4a06e6aac85076fb77068ac52386a4dd1ae7dc4864ed7`；
- runner v1 的常量仍指向请求 v1，SHA
  `74dd11be4dc16b8a738e5cb634316d25e88f5eb9fdbcfd4ff23260e52958fc2d`；
- runner 输出：`REFUSED: Refused: GPU-status approved bytes differ`。

这是一项部署绑定缺陷，也说明 Claude 复审 158 的限定范围 PASS 没有发现 v2 文档与 runner
常量之间的运行时错配。复审 158 本身没有运行 runner 或真实 GPU 查询；其 canonical 回复
不改，但后续不得凭该 PASS 重试或称查询已完成。

policy 已在读取结果前重新上锁，最终 SHA
`37e9e7c99edff9321555ea5ee2282829d68b52ccb7da7e1eb20fde7a1f4ae5d6`。本次不重试，calib08
占用继续保持且未释放。完整执行方式、权限请求和 SHA 见
`GPU_STATUS_EXECUTION_METHOD_RECORD_V1.md`。
