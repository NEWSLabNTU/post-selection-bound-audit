# CL417 S1 激活回执异常的独立只读核验

#3024 原始 stderr SHA-256 为 `523bb7120b8080f4d2978aaa653c537989f92831859525efffef34a53cc26377`。启动器在调用状态报告后才出现 UnboundLocalError。冻结的读回入口共享该错误。已有激活保留，现场不写、不改、不重发。

按派发的回执异常分支，独立读回至原控制根的 manifest、装机原件、ACTIVATION、SPAWN、state、锁和首末回执，绑定 Linux boot、UID、PID、出生、SID 和 argv。核验四份 raw SHA，再用其原始 framing、judge summaries、回执的完整覆盖和 trigger 推导结论。初轮建议在 17:22 台北时附近读回，依据 #3022 估得第 24 轮进程约 17:19 发布，加观察间隔及比较用时。

运行前核对 `status_direct_241.sh` SHA-256 `da605f1dad34dfd0daae33b94448f8998f6ce484180914591f33ca3df5f7dfe6` 和 `verify_direct_241.py` SHA-256 `cd05d33b7e0725ecdfafcf7dabd3c84b75be6f15b0ca589c3293c23c728a4747`。

| 核验 | 应通过 | 单项反例 |
|---|---|---|
| 任务回执及原始流 | 自测用合成回执和四个原始流，按路径及内容重算 | 更改 stdout 一处，拒绝摘要 |
| 首轮接手 | 已持锁的同一身份有正式完整回执，推进至合成的第 24 轮 | 缺首回执只标 LIVE_PENDING，身份不符标 OWNER_UNRESOLVED |
| SSH 时间与归属 | 正式读回的 SSH 晚于唯一激活连接结束，四份原件 pins 与 #3023 一致 | rc、时间或身份不符时保存输出并停下，保留本地静默 |
