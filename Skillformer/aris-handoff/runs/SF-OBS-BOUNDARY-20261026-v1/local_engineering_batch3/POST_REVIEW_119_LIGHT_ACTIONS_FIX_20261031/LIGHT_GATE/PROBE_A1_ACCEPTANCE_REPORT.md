# handshake-probe 第 1 次：验收报告（执行请求 v5 第 4 节）

结论：工程 PASS。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

| 条件 | 结果 |
|---|---|
| returncode | 0 |
| timed_out、transport error | false、空 |
| stderr | 0 字节 |
| stdout 第一行 | `SKILLFORMER_READY f59a2208…cef4`，与固定 worker SHA 相同 |
| 探针结果 | `go_accepted=true`、`data_opened=false`、`files_written=false` |
| READY 到 GO | 0.0091 秒（上限 10 秒） |
| 总用时 | 1.75 秒（上限 150 秒） |
| 重试 | 没有 |

`SUMMARY.json` SHA `14e87192acbe8da556a488a848b38ce55f72d28c1a0245485a5e7cd0f3e5bee7`，状态 `HANDSHAKE_PROBE_PASS_PENDING_ACCEPTANCE`。

## 这次验证了什么

- READY 和 GO 经过真实的 `ssh.exe`、sshd、账号 shell 和 `timeout`、`env -i`，双向都通。这是此前所有测试都替代掉的部分。
- 服务器上的 Python 环境能以 `-E -s -B` 从 `tools/scaleout_v2` 导入 worker v11。
- READY 行里的 SHA 是探针在服务器上对已上传的 worker 文件现算的，与本机相同。这是对 tool-upload 的一次独立回读，只覆盖 worker 这一个文件。

## 没有验证什么

- READY 到 GO 的 0.0091 秒是这一次的观察，不代表网络负载下的时间。
- worker 的主流程、门禁、supervisor、提取器和回执都没有在服务器上运行。探针只导入 worker，调用它的握手函数。
- `go_accepted`、`data_opened`、`files_written` 是探针自己的报告。探针源码（`scaleout_handshake_probe_v2.py`）只做握手和打印，已经过复审。

## 连接是否正常结束

ssh 退出码 0，没有传输错误，没有超时。按占用约定第 2 节，这个动作的连接正常结束。作者没有连接服务器去看 sshd 是否已退出。

## 批准和执行方式

- 用户回复“批准”二字，回答的是执行者列明的问题（handshake-probe 第 1 次，占用仍有效）。这次的问题没有逐字列出窗口和 VPN 条件，但前一条消息说明了这些。
- 另一主线的占用确认在 23:02 给出，覆盖三个动作，尚未释放。
- gate open 23:07:54，runner 只运行一次，命令与请求 v5 第 3 节逐字相同，只对这一条命令用 `dangerouslyDisableSandbox=true`；gate close 23:08:07。
- policy：open 前 `7f6d7599…8b05`，open 后 `d264f4b3…c80b`，close 后 `e267800c…965f`，全部开关关闭。
