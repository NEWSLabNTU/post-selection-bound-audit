# d0b07 init 与 K 线互斥记录 v1

状态：ACTIVE_UNTIL_D0B07_FINALIZATION。

- 用户批准原文 SHA-256：1cacb3e1f6b38a900d9154c6bd49c60c79495afa6a806ff34e68222d99ba9713。
- Claude 有限复审回复 SHA-256：bc1a320819a31b7b66986a6b4c926f61b30365c0633e97ea65acba93164f206f。
- init 执行时刻：2026-11-02T23:56:25.290824+08:00（由 audit 的 UTC 时刻换算）。
- init 前 policy SHA-256：046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5。
- init 后 policy SHA-256：5c5a6f3fbebe794b1b53e61695ced80748a9b7c8817bfa0dc14a5523e2f01abe。
- init audit SHA-256：82405b33bb4e21d6f8ebafb2b5b953fcc58cfa30c05eb2c4027c98848b858eea。
- 非目标 policy 条目 76 个逐项相等；d0b07 的 18 个授权开关全 false，execution_forbidden=true，两个动作 attempts=0、NOT_STARTED。
- 从本次 init 起，到 d0b07 收尾登记完成为止，K 线不得 init 或 open 任何真实 policy 条目。
- 04:00 前不得 open d0b07 gate，也不得连接服务器。

该互斥记录不授权服务器连接、真实数据读取或任何 K 动作。
