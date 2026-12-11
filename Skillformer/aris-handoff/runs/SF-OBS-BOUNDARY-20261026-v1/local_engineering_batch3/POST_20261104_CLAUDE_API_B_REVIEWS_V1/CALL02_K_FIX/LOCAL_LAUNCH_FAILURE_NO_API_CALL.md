# Call 02 首次本地启动未调用 API

执行器在构造 HTTP 请求前发现提权进程未继承 `ANTHROPIC_API_KEY`，返回拒绝。没有连接 Anthropic、没有 API request ID、没有 token 用量、费用为 US$0。该目录只含本地输入 manifest 和无密钥请求副本。

随后从 Windows User 环境把密钥仅注入新子进程（不输出、不写盘），在新目录 `CALL02B_K_FIX` 完成唯一一次实际 API 调用。不是 API 重试。
