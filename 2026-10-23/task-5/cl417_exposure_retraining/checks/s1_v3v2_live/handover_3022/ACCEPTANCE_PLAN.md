# CL417 S1 接管验收计划

Tier 2

派发 C02 继承的 C05、C06 科学判据适用。#3022 正式回执固定初值 23。以下检查先定后跑，现场验证另用独立的 C07 连接。

| 性质 | 检查 | 应通过 | 单项反例及预期 |
|---|---|---|---|
| 本地单一发送者 | freeze.py、verify_local.py | #3020 至 #3022 已收毕，单一排他启动预留，观察器申请非阻塞排他锁 | 同目录再次激活，预留已存在且启动调用计数仍为 1。注入已有锁时二号观察器被拒绝 |
| 迟到与合并发布 | verify_local.py | 完整 1、2 合为一次目标。第 3 文件出现时触发一次 | 第 3 文件未出现或末行不完整时保持待观察。第 2 轮已记入 cursor 时不再发送 |
| 运行身份 | verify_local.py、verify_241.py | #3022 原始 B_PAIR 和两边路径被接受，241 回读核两个 native ID、boot、UID 和 v3 job/entry 出生 | 将 B_PAIR 的 v3 ID 改一处，判定 INCOMPLETE 并不推进 |
| 差异停止 | verify_local.py | 原始 #3022 由原 judge 返回 0，46 条配对摘要通过 | 换一条允许路径为 source 路径，原 judge 返回 10，首项差异保留，节点处置为 DISCREPANCY |
| 残缺回执 | verify_local.py | 原始 #3022 含结束标记且覆盖至触发目标 | 少一条 R_END 或目标前进而实际覆盖不变，两者均不得推进 |
| 启动回执丢失 | verify_local.py | 实际排他创建的激活预留和身份允许读回，观察器请求新会话 | 仅丢启动回复，模拟第二次进入在启动前被原预留挡住。送达不明确时远端走 status 读回 |
| 字节和远端独立性 | verify_local.py、verify_241.py | C05 原字节以管道经 Bash stdin，C06 以原始 stdout 路径为参数。独立读回启动 SSH 结束后的同一 PID、birth、SID、boot、原始 SHA 和新回执 | 远端摘要或对象身份偏离就拒绝。在可完成的本地正例上用实际 C06 |

检查脚本和程序 SHA-256。

- controller.py `50295643270b0d4cb4b9a059e7f8b6345e8b383de6efbf03011113e180bf7cd0`
- freeze.py `687b9a5a3848595986212de524d282026d0b7d8a409fc4cc5b4dd0c6ea3a6f03`
- verify_local.py `123fbacdfeeef8e7fe41f8279f4a5b8e71661d69b298838fd9eaf978fa326cd7`
- verify_241.py `db49b0edc4d18002ec43ce6266c8a20436d6833098d352d86f1c822a50dcb994`

Windows 本地以同一文件重复排他创建验证真实预留，并注入 flock 冲突。Linux 内核锁、断开后的实际进程身份和首份新回执以 241 只读回执为准。
