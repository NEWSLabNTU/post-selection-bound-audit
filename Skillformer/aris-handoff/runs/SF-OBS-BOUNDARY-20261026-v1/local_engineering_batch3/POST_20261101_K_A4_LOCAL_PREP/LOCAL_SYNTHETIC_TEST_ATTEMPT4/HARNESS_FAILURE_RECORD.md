# LOCAL_SYNTHETIC_TEST_ATTEMPT4 捕获器启动失败记录

- 状态：`HARNESS_STARTUP_FAILURE / TEST_PACKAGE_NOT_COMPLETELY_RUN`
- 失败位置：`run_local_synthetic_tests_v4.py` 在首个测试进程返回后、为测试文件重算 SHA-256 时失败。
- 原因：捕获器从目录对象计算仓库根时多取了一层，错误地把工具目录解析成 `D:\Codex\aris-handoff\tools`。
- 已发生的测试动作：首个 Windows 合成测试进程已被启动；其 stdout、stderr、exit code 保留在本目录。此后测试未启动，未生成 `summary.json`。
- 未发生：服务器连接、真实或 mini 数据读取、数组打开、K 运行、K 冻结、A4 运行、policy 修改。
- 处理：保留 v4 和本目录；新建 v5，改用新的 `LOCAL_SYNTHETIC_TEST_ATTEMPT5`，不复用或覆盖本目录。
