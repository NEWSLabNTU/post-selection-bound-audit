# full-stat 第 2 次尝试 SSH 传输失败报告

日期：2026-10-31。合同：`SF-OBS-BOUNDARY-20261026-v1`。尝试号：`n=2`。

结论：`FAILED_CLOSED / SSH_OR_TRANSPORT_FAILED / NO_RETRY / NOT_ACCEPTED`。

## 1. 批准与启动前门禁

用户确认另一主线无服务器动作，下一次 preflight/launch 在 20 分钟以外，并只批准 full-stat 第 2 次尝试一次。启动前逐项核对下列绑定，全部通过：

- 复审 095：`141ab79329c0343a07c8c86ef6c5fd32ae59639451745cd378de95f30f6917a4`
- 复审 096：`9762012496dcbcc32d8c4320522287ea495ae2b2f6c7e8fcb6b5c08b4568f188`
- runner v2：`588531bff9d976e222a2a6fd418eea43d6948771782c7aa02eb32b85f244ac47`
- 动作三请求 v2：`a30363733918c50478b79153bfbf5205eaa0421c7e1053537bfb705b43e1686a`
- `full_stat_execute_v1.sh`：`114d7d687a47ca1cf666f69e4f0e066f55caf87766f73245e658c7487cc8bffe`
- request JSON：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`
- policy updater v2：`92fdc3c6fd8f2ad86b52477ffe4f7eb20b2e236e972d475eeb4fa529765452a5`
- 真实 policy 启动前：`887a9edd4c24f24c60920423daeb32f8663d21663cbb080d120cdfe6c3e895a4`

`FULL_STAT_EXECUTE_V2_ATTEMPT2` 启动前不存在。approval JSON SHA-256 为 `7ea72da77f5d677082ff9ef6ba75728eb4628329c0bc7855f4252c5db43e787a`，包含用户批准全文、`other_mainline_server_action_running_user_confirmed=false` 和 20 分钟确认。

## 2. open 与唯一执行

open 模式 exit 0、stderr 0 B。open audit SHA-256：`08126350c15a0dca764493badadfd8711bf0ea0032f2e5c716842a8ec1d26120`；policy 从 `887a9edd…95a4` 变为 `43d296c4bf0b2ebf10a7147da66620a1e8efb1cdc7bf5f69c00a11115a3a9fe5`。45 个非目标条目相等，恰好四个授权开关为 true，`execution_forbidden=false`。

随后只运行一次请求 v2 第 5 节的确切 PowerShell 命令。没有在 open 和 close 之间编辑 policy。

## 3. 执行结果

本机调用层报告非零退出；runner 的落盘主证据为：

- `SUMMARY.json` SHA-256：`04d3c9431a014bb376eabd0d2660e9b0c210272611b843d82a5e8c7a6bcd77bc`
- summary schema：`skillformer_full_stat_runner_summary_v2`
- summary status：`SSH_OR_TRANSPORT_FAILED_REMOTE_STATE_INDETERMINATE_NO_RETRY`
- step returncode：`255`
- elapsed：`0.39 s`
- `stream_complete=true`，`transport_error=null`
- step receipt SHA-256：`dd3c57cc9185924867eac14fd6737594f11e2d83f6a8f169dd00b2bc43dec9ee`
- stdout：0 B，SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- stderr：61 B，SHA-256 `ccf63b34ad17d2bf800ea92ca91c44268b38279e4cee78d965f37f5a55073086`

stderr 完整内容：

```text
ssh: connect to host 10.4.42.243 port 22: Permission denied
```

没有服务器 preflight 输出，没有 canonical stat report，没有路径身份结果或实际 DB/GPKG 总大小。远端脚本是否进入执行没有成功证据；runner 按保守口径记为远端状态不确定。不能登记 full-stat PASS，也不能进行第 6 节的 352/3,295/4 身份验收。

## 4. 先上锁再读取证据

执行器返回后，在读取上述运行目录前立即执行 close：

- close exit 0，stderr 0 B；
- close audit SHA-256：`3b8b78ffa738c950a420352475d1831116306bf6649e128b0d369fe08790d615`；
- close 的 before SHA 来自 open audit：`43d296c4…9fe5`；
- close 后 policy SHA-256：`ffa1c2e188563f48d33d03a8bea50fac0bb23881d5766b95a49a50847261f171`；
- 19 个授权开关全部为 false，`execution_forbidden=true`；
- 45 个非目标条目保持相等，目标 value 外原始字节保持不变。

按复审 096 P3-1，open/close 工具不更新状态文字。close 后 `status`、`claude_cross_family_review_status` 和 `full_stat_v2_preparation.status` 仍保留旧文字；这些旧文字不是本次运行结论，本报告和 tracker 才是第 2 次结果记录。

## 5. 请求 v2 第 6 节验收

| 门槛 | 结果 |
|---|---|
| runner/SSH returncode 0 | **FAIL**：step returncode 255 |
| 无 transport failure | **FAIL**：SSH connect 报 Permission denied |
| stdin stream complete | PASS（只说明本机向 ssh stdin 送完固定脚本字节） |
| canonical stat report | **FAIL / 不存在**：stdout 0 B |
| 352/3,295/4 计数与逐项身份 | **未执行** |
| `data_opened=false` 等报告字段 | **未产生报告，不能认定** |

总判定：`NOT_ACCEPTED`。

## 6. 停止边界

没有重试、清理或放宽门槛；没有第 3 次尝试，没有 stat 报告上传、地图复查、提取或其他服务器动作。本轮不作自审，等待 Claude cross-family 复审。
