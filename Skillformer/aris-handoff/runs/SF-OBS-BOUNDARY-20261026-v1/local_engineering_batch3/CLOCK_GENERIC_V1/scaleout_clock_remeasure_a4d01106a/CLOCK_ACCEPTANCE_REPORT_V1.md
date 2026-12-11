# A4 D0 前置时钟测量验收

**FAILED**。条目 `scaleout_clock_remeasure_a4d01106a`，ATTEMPT1。宿主 VPN 初次未连接，按用户明确批准拨号一次，复查确认 NEWSLAB442。时钟 runner v8 仅尝试一次 SSH，唯一远端命令为 `/usr/bin/date -u +%s.%N`。

SSH 连接 22 端口超时，退出 255，耗时约 15.437 s。stdout 为 0 B，stderr 为 64 B，SHA-256 `a7e3f963c6712096600c005e8e61ab8bf9f30a5d809ed574782a8f3687fcf2cd`。没有测量记录或可校验的服务器时间。SUMMARY 状态 `CLOCK_MEASURE_FAILED_NO_RETRY`，SHA-256 `e26e48a6cb3b6523078cabb6f08e8b098709e7407d3b7eaa0b6ff29ef738e850`。

按 kbr1106a 的流程，runner 返回后先 close，再读证据。close 已确认该条目全锁。本次按前置失败停止，D0 角色汇总未定稿、未 init、未 open、未运行。证据与 `read2-final-20261105-hold` 保留，未重试或清理。
