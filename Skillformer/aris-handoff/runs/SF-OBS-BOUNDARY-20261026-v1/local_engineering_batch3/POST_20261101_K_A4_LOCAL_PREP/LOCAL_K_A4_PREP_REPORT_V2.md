# K/A4 本地修复报告 v2

- 上轮复审：trace 153，Claude Opus 5.5，cross-family，会话不是 fresh，唯一 blocking
  是 adapter 无法从混合角色完整时间线选择冻结 A。
- 修复：新增 `formal_k_a_filter_integration_v2.py` 和对应测试；v1 保留。
- 选择规则：按 `recording_id` 先选冻结 A，再验证；其他角色不验证、不保留。
- 测试：最终 attempt 5 在 Windows/WSL 上覆盖 filter v3/v4、adapter v2、A4 gate，
  共 8 个测试/平台组合退出 0；adapter 本身每个平台 6/6。
- 历史失败：attempt 4 是捕获器根路径错误，已记录且未覆盖。
- 未发生：服务器连接、真实/mini 数据读取、数组打开、K 运行/冻结、A4 运行、
  policy 修改。
- 当前状态：仅候选，等待 Claude 单轮重审；真实 K 继续锁定。
