VERDICT: PASS（rcharv5tools01 工具上传，限定范围核对）

本结论不授权执行。

- 目标是新目录 `tools/scaleout_rchar_v5_v1`。如果该目录已存在、是符号链接或有冲突，就直接失败，不覆盖、不清理、不重试。
- 上传 12 个依赖文件，上传后逐个回读 SHA。
- 走 runner v5 的 control-upload 路径，本地测试已走到 SSH 边界，脚本 173,517 B。
- 共存设置为 `running=true`，使用本目录下的 WK V2 决定副本（`b6610756…`）和同目录的回复原件（`37d21c65…`），符合 gate v10 的要求。

额度所限，本次只核对了请求的范围和绑定，没有亲自走真实入口。

审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。
