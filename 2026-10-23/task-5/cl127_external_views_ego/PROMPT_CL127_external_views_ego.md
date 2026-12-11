# CL127：用中立材料询问 Fable 5.1 关于评估目标为 ego 的意见（API 调用一次，原样保存）

执行方：Claude Code（本机）。只做一次 API 调用和本地文件写入。OpenAI 一侧由用户另行在 Codex 会话中发送，本任务不涉及。不连服务器，不修改任何已有文件。
工作目录：`D:\Codex\2026-10-23\task-5\cl127_external_views_ego\`。

## 输入
- `PACKET_EGO_TARGET_v1.md`，SHA256 `2cc5a597f8e1da121b1902e9ebbf857f3f30e5b3804c912c27145c2b279b289d`。先核对，不一致就停。

## 调用（一次，失败就停，不重试）
- 只发一条 user 消息，内容就是材料包全文（按 UTF-8 读取，原样发送）。
- 不加 system，不加任何前言、后记或追问，不提供工具。
- API key 只从环境变量读取；不打印，也不写进任何文件。环境变量里没有 Anthropic key 就停下报告，不要向用户索取，也不要从别处找。
- Anthropic Messages API，模型 `claude-fable-5-1`；`max_tokens` 取较大值（例如 16000）；其余参数用默认值。

## 保存（目录 `response_fable51\`）
- `response_raw.json`：完整原始响应。
- `response.md`：只放模型的最终文本，逐字照抄，不改、不删、不翻译、不加标题。思考或推理内容如果单独返回，另存为 `reasoning.txt`，不并入 `response.md`。
- `request_meta.json`，包括：
  - 模型、端点、非默认参数；
  - 发送内容的 SHA256；
  - 发送和接收时间（UTC）、HTTP 状态；
  - 调用次数；
  - usage（token 数）。

## 禁止
- 不总结、不评价回复；分析由审查方与用户来做。
- 不修改材料包，不追加第二轮对话。

## 交付
- `SHA256SUMS_CL127.txt`，覆盖 PROMPT、材料包和 `response_fable51\` 下的全部文件。
- 一段不超过 5 行的完成说明：调用是否成功、usage、文件位置。
