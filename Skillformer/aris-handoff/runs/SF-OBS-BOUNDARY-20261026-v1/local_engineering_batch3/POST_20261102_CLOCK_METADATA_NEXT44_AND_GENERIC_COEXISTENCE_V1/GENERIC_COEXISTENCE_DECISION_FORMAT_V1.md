# 通用共存决定文件格式 v1

状态：`LOCAL_DESIGN / NOT_REVIEWED / NOT_AUTHORIZED`。

当 `other_mainline_server_action_running_user_confirmed=true` 时，一次未来批准必须绑定一个
绝对路径的普通 JSON 文件，并固定该文件的 SHA-256。文件只允许以下四个键：

```json
{
  "schema": "skillformer_cross_mainline_coexistence_decision_v1",
  "other_mainline_job_name": "另一主线的作业名",
  "user_coexistence_decision_verbatim": "用户关于该作业共存的决定原文",
  "other_mainline_reply_sha256": "另一主线回复文件的完整 SHA-256"
}
```

批准 JSON 必须同时逐字重复 `other_mainline_job_name`、用户原文和回复 SHA，并提供决定文件
路径及决定文件 SHA。门禁在打开前、需要适配的 runner 在 SSH 边界前，均核对决定文件
SHA、schema、精确键集，以及三项重复值完全一致。

当 `other_mainline_server_action_running_user_confirmed=false` 时，决定文件路径、决定文件
SHA 和上述三项重复值必须全部是 JSON `null`。旧的 T7 专用字段不属于新版批准 schema。

本格式不构成任何共存决定，也不授权连接服务器、读取数据、写服务器、GPU 或训练。真正
共存时仍须由用户明确给出作业名、决定原文和另一主线回复的固定 SHA。
