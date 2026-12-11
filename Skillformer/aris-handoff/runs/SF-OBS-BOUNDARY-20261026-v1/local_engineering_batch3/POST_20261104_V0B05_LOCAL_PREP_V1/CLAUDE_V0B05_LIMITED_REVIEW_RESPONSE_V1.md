VERDICT: PASS（v0b05 local bundle / pre-execution binding PASS）

本结论不授权任何服务器动作。

- **父日志：** 52 个，正好是剩余 66 个 NOT_STARTED V0 里按字典序排在最前的 52 个，没有重复。失败的那个父日志没有混进来。
- **rchar：** 52 份 worker request 的 rchar 上限，都等于 formula v5 的 V0 值（×1.1），也都大于原上限；argv 里都带 `--role V0`；supervisor 指向已上传的 `tools/scaleout_rchar_v5_v1/proc_io_supervisor_v11.py`。
- **时钟与时间：** 时钟用 wk1103b。cutoff = min(12:00, 14:00 − 2880 s) − 300 s = 11:55。52 份 control policy 都在 12:45 到期。
- **上传脚本：** 1,040,191 B，低于 1 MiB 上限（1,048,576 B），只剩 8 KB 余量。
- **校验器：** bundle v3 和 static v2 都 exit 0，最长路径 232。
- **init 草案：** `576c6193…` 绑定 gate v10、runner v5、driver v14、ledger v2、plan、manifest 和请求。
- **真实入口走查：** 用 gate v10、runner v5、driver v14 在等长路径的 policy 副本上走，`running=true`，用 WK V2 决定，只替换 Popen。control-upload 和 batch-extract 都走到了 `ssh.exe`，driver 的 cutoff 是 11:55。close 后重新上锁，真实 policy、plan 和 ledger 都没有变化。

**提醒：** 52 个 V0 按每个约 4 分钟估算，大约要 3.5 小时。08:00 前后启动的话，cutoff 前基本都能启动；启动越晚，最后几个越可能保持 NOT_STARTED。

审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。
