VERDICT: PASS（d0b07 local bundle / pre-execution binding PASS；定时方案 PASS，附两项执行条件）

这个 PASS 不授权任何服务器动作，也不是数据验收或科学结论。

## 核对（全部成立）

1. **清单：** manifest（`78a28797…`）列出的 27 个文件，SHA 全部相符。真实 policy 为 `046f3c25…`，其中没有 d0b07 条目。
2. **父日志：** 共 40 个，取自 D0 revision 184（`58395a29…`）。字典序、无重复、全部 `NOT_STARTED`，正好是排除首个历史 D0 之后的前 40 个（排除后剩余 81 个），其中 Pittsburgh 15、Singapore 25。plan 固定了这个 revision 和 SHA。
3. **时钟：** 用 t8c1102b（`58c013be…`），真实 driver v13 的 `validate_clock_measurement` 接受。测量时间是 19:52:00，到 07:50 仍不满 24 小时。
4. **时间：** cutoff = min(07:00, 09:00 − 2880 s) − 300 s = 06:55。两个校验器和 policy 副本上的真实 `validate_plan` 都算出 22:55Z。40 份 control policy 的到期时间都是 07:50，满足 ≥ cutoff + 3000 s。
5. **校验器：** 我用 CLI 重跑了 bundle validator v2 和静态检查器，都 exit 0，最长路径 232。控制脚本 801,455 B，小于 1 MiB。
6. **init 草案：** `b50bcf0d…` 精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求，role 为 D0。执行请求、定时方案和准备报告里出现的每一个 64 位 SHA，我都和真实文件逐一对过，没有未知值。
7. **真实入口走查（等长路径、policy 副本、只替换 `Popen`）：** gate v10 用真实 init 草案 init，用真实 T8 决定 JSON 的五项字段 open；control-upload 走到 `ssh.exe`、`shell=False`。然后在新副本上登记合成 control PASS，open batch-extract，driver 的 cutoff 是 06:55；worker 的 `Popen` 被捕获，`worker_argv.json` 与捕获的 argv 一致；close 后重新上锁。真实 policy、plan、ledger 都没变。
8. **定时方案：** 写明了 04:00 前不开 gate；05:30 后不启动 control-upload；每一步都重查 binding、时钟年龄和截止时间；open 后重读 policy；先 close 再读证据；control 不 PASS 就不进入 batch-extract；不重试、不清理、不重连，出现异常一律 hold。正常完成后是否释放 hold，由批准文本决定。

## 执行条件（写进批准里，不需要改文件）

**C1. 定时机制不得是新的、未经复审的代码。** 方案 §2.4 已经写明这一点。今晚的做法是：由 Codex 自己的会话在 04:00 被唤醒，然后照这份方案逐步调用已复审的 gate 和 runner CLI。如果只能用新写的脚本或 Windows 计划任务来实现，就是第二级工具，今晚不做。

**C2. VPN 只能在动作开始前检查和重连。** 在 control-upload 和 batch-extract 各自 open 之前，先在本机检查：`Get-VpnConnection -Name NEWSLAB442` 的状态为 Connected，并且 `10.4.42.0/24` 的路由存在。这一步不用 SSH，也不连 22 端口。如果没连上，只允许执行一次 `rasdial NEWSLAB442`，不带任何账号或密码参数。弹出凭据窗口或报要求凭据时，什么都不输入，等 2 分钟再检查一次。还是没连上，就记 `NOT_RUN_VPN_UNAVAILABLE`，不 open，hold 保留。runner 运行期间如果断线，只能 fail-closed，hold 保留，交给用户决定；不能重连后续跑、补跑或重跑。这一条只补充“开始前的检查”，方案 §6 里“不自动建立 SSH 重连、重试、续跑”的规定不变。

## Non-blocking

1. 全量读取一（full_v2）和 d0b07 都会改真实 policy。从 d0b07 init 到收尾登记完成，K 线不得 init 或 open 任何真实条目。
2. T8 可能在 04:00 还没结束。门禁会照常判断；双方争用资源属于用户共存决定已经接受的代价。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地文件，所有走查都在 policy 副本和临时目录里进行，临时目录已经删除。没有连接服务器，没有改真实 policy。
