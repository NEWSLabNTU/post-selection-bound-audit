# 通用共存门禁本地测试执行记录 v1

状态：`LOCAL_TEST_PASS / CLAUDE_REVIEW_PENDING / NOT_AUTHORIZED`。

## 最终有效运行

- 解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，
  Python `3.9.13`；调用方式 `-I -B`。
- 先对 8 个 Python 文件逐字节 `compile(...)`：`syntax_ok 8`。
- 最终证据根：`D:\Codex\Skillformer\test-evidence\GCO_V1_ATTEMPT5`。
- 测试进程退出码：`0`；`12/12` PASS；耗时 `0.399 s`。
- `SUMMARY.json` SHA-256：
  `5bb7aca75a4ee11b952e2989701640cd5f6653a88bcef2551c3f573dc97f052a`。
- 测试只复制真实 `execution_policy.json`；真实 policy 未修改。批次、时钟和首个 D0
  元数据三条链均使用真实 gate 和真实 runner，分别覆盖 running=true 和
  running=false；只在 `ssh.exe` 的最终 `subprocess.Popen` 创建边界替换调用，未创建网络
  进程。时钟额外验证 preparer v3 生成的 init 精确绑定新 gate、runner 和请求。
- 负例覆盖：决定文件字节被改导致 SHA 不同；批准重复的作业名、用户决定原文、另一主线
  回复 SHA 任一不一致；running=false 却有任一非 null 共存字段。各负例均在 SSH 边界前
  被拒绝。

## 保留的历史尝试

- `LOCAL_TEST_EVIDENCE`：早期 harness 的 batch init schema 写错，且 clock records base
  未预建；结果无效，证据原样保留。
- `LOCAL_TEST_EVIDENCE_ATTEMPT2`：长包路径触发 Windows 路径长度问题，未作为工具行为
  结论，证据原样保留。
- `GCO_V1_ATTEMPT3`：在请求/记录绑定补齐前的 9 项测试通过；不是最终版本。
- `GCO_V1_ATTEMPT4`：补齐绑定后的 12 项测试通过，但随后只更正了源码说明并刷新固定
  SHA；不是最终版本。
- `GCO_V1_ATTEMPT5`：当前文件和固定 SHA 的最终有效运行。

本记录不表示 Claude 已复审，不初始化真实条目，也不授权服务器连接、数据读取、GPU 或
训练。
