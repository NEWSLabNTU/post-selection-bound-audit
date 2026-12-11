# calib03 占用释放记录

- 占用依据：`HOLD_TEXT.txt`。本次占用由用户本人担保，另一主线没有自行确认；用户在收到释放通知前不给另一主线服务器批准行，时间到了不算释放。
- 释放判断记录时间：2026-11-01 11:08（Asia/Shanghai）。
- 释放依据：执行请求 v4 第 5 节。动作一 control-upload 的 SSH returncode 0、stream complete、无 transport error、stderr 0 B；动作二唯一 worker SSH 正常返回并经 driver 登记为 `ENGINEERING_ACCEPTED`。唯一已启动父日志有通过检查的 parent receipt，回执生成链要求 supervisor `group_clear=true`、最终计量完整且无错误/触发；`unclosed_running_parent=null`。
- 释放结论：正常路径三项条件全部满足，可以释放。不需要、也没有建立额外服务器连接或残留查询。
- 释放通知：由本轮最终答复明确告知用户“calib03 占用现已释放，可以恢复给另一主线批准行”。聊天消息的实际送达时刻由客户端记录；本文件不推测更精确时刻。
- 如果用户是否实际恢复另一主线批准流程需要作为协调事实记录，应以后续用户说明为准；本文件只记录执行者已经发出释放通知。

本记录不授权新的服务器动作、重试、loader、数组读取或科学分析。
