# CL417 修补交付与复审｜watcher v5r3

Tier 2 - 无人值守作业若错误清理，会影响共享主机的进程或使训练继续占卡。恢复要保全作业与证据、单独复核新身份。
Action: none

**决定：接受两项修补作为本地候选，维持生产 HOLD。** 本文件是对原 WALK W5、W9 和旧版故障报告的补充。两臂的顺序、M_Y 后续的 1–100 轮判据、初态实测要求和负责人的放行权继续适用。[C18][C19][C20][C22]

## 已核对的修补与证据

| 项目 | 改动与原始证据 | 处置 |
|---|---|---|
| 启动后写回执失败 | 修订 watcher 给 smoke 子树添加一次性尝试标识，将实际启动纳入异常清理。范围限定为同属主、部署目录、标识和角色，发信号使用持有的 pidfd。正式训练调用保持原环境。[C04] | 实际 bash 子进程与 Linux 进程在隔离空间运行。回执失败和持续日志失败均按 entry、job 顺序清理，留存当次进程数为零；同名旁观进程存活。已有目录冲突时未发信号。[C09][C10][C11] |
| 原停止规则 | 正常达到行数与峰值边界、单改峰值、单改行数并推进超时均按计划核验。[C02][C12][C13][C14] | 正常分支进入模拟正式启动；超峰值和超时均 held。时钟和峰值为夹具，进程与信号为真实 Linux 操作。原 13 案回归通过。[C08] |
| GPU 卡门 | 四个启动脚本先查总线，再核验 used、total 为十进制数字。合法输入维持原资源规则。每个脚本分别验证合格、空间不足、读数无效和卡身份错误。与原脚本从空间检查至最后一行逐字节相同。[C07] | 真实本机错误卡测试得到明确 STOP、退出码 3 且没有部署。最终包的脚本、看守程序、摘要表与安装器内嵌字节已核对，bash 语法通过。[C07][C21] |
| 打包与绑定 | 最终交付为 package_final/install_watch5_241.sh 与 watch_241_v5r3.py，四份 start 见 package_final/scripts。旧包装器绑定的 r2 安装器摘要不适用于候选。[C04][C05][C06][C22] | 后续若审查通过，另行绑定安装路径与获准字节；本地审阅稿不能用于生产安装或写 token。 |
| 真实服务器 | 241 的只读记录显示 GPU1 总量 32607 MiB，已用 28957 MiB，空闲 3650 MiB。v2 的 job.pid 指向对应命令，未见终态或 watch5、新臂目录。[C16] | 不在该时间窗口进行正向 GPU 演练。A 的真实启动交接、B 的正式 GPU 首次前向，和 C 中真实训练 entry 的停止仍缺现场证据。未部署、未评分。 |

## Claude API 复审及逐条处置

一次 claude-opus-5-5 请求，输入 7922、输出 1474 token。审阅输入为 research-core、修订相关函数与卡检查片段、测试结果；其结论限于收到的片段，接受两项修补并维持 HOLD。完整原文在 CLAUDE_REVIEW.json。[C01][C15]

- **进程清理。** 复审指出若后代主动擦除环境标识或脱离可见的部署路径，可漏检；SIGTERM 后仍存活的进程不能算已清理，保留现场由执行方报告。摘录中 do_arm 会抛异常；完整 watcher 的 main 捕获它并调用 hold，尽力写状态与告警。日志磁盘不可写时，持久化回执仍可能缺失。[C04][C10][C15]
- **MPS。** shell 端的 MPS 计数可能把命令失败解释成零，属于启动快照的限制。已对照四包中的 job_formal_local.py：在进入训练前另查命令返回码、输出完整性、进程表和 MPS；查询未知或不允许启动时不会进入训练。快照与使用时刻之间仍可能变化。[C07][C15][C17]
- **现场代表性。** 本地验证了所有权隔离、故障路径和原顺序。缺乏在真实 GPU 上完成首次前向的记录，也未以生产身份验证共享环境下的清理。因此维持原证据清单中的现场要求。[C08][C15][C16][C19][C20]

执行及阅读记录：审读原裁定、WALK、EVIDENCE、旧故障、生产者与消费者后建立 PLAN.md。FINAL_INPUTS.sha256 在最终测试前登记源文件、计划、检查器与用例，收尾复核 17 个条目。曾测试中间候选，修正异常路径的诊断文字后重新生成并验证最终候选。上下文抽查原 13 项中摘要排序首位的 gate_blocked_by_process：阻塞、解除、启动顺序与原检查器一致。未读取保护数据或未来运行输出。[C02][C03][C07][C08][C18][C19][C20][C23]

```claims
C01 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/skill.sha256 | 16a17a7e1bcc4d4a519d4a160b05184901481c1f9f3c7771d76bbc66b705d35d
C02 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/PLAN.md | 37371271a7c4027d2e3818df184b55242d72919dde039d7cab998a108959670e
C03 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/FINAL_INPUTS.sha256 | 23d2635d0bf280a85e036733d0b7e4f78d2f7d5788b552e9de48a967eac23262
C04 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py | 9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5
C05 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/install_watch5_241.sh | e596f224be1ade04855cb0ceb91456221aec82005df652c9da57254077e80803
C06 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/SCRIPT_SHA256.json | 40faf538eae0d588a9cf0d0cdb32253ee1dc2ef72258a7f566d8e801e598de3c
C07 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_package.txt | f62eb2289779ac521f04008fb5c8e6f00316d67c99fca5af5124883976b65b07
C08 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_regression/verdict.txt | 5c8e2bc5611712c7cf170a617d7a8758735223aba55941608fe4f4c2794532cc
C09 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_receipt.txt | aaecfcde7389f3b6aee6e1921886f70deaab460d063a4b31575d950cc9032c36
C10 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_disk.txt | 2769d6c92bf6c559864fdb30ed748b0cd3f4ac03a9222d00e7f277a0ef4a9301
C11 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_conflict.txt | ac23637581df7cffdc401c1c3c52f49c53ce2e4bf312b802d3622dfaa9914ae0
C12 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_peak.txt | cdba702a74632717ccd2c55c46b90020bd0cb634f52deee5a23ca2fe151d58de
C13 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_timeout.txt | 1030510ee8c487d259c683915406c92f67d660a18c1c803f04440a73da9ad308
C14 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_pass.txt | b748fd2daf118578c3c4f9bfc4845eb46867562936c6959c9ffbcab1700067ee
C15 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/CLAUDE_REVIEW.json | 4019c602486c3c1bc91ff0c77a10a80d9ffa74ed16db9bdaaf826aaa37531c1e
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2780_10.4.42.241/stdout.txt | 552c8078233a9865d972af77fda01bba8b9a3a1e3fb4595ab8741873e5a968ad
C17 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C18 | sha | cl613_cl417_cl612_gate/opus_repair_20261124/REVIEW_CL417_20261124.md | 599afc09a98ed375f5b7756257d4ba911f62a6699b0f5a20c8bb8edf04c184be
C19 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C20 | sha | cl613_cl417_cl612_gate/EVIDENCE_CL417_v3_MY_20261124.md | 87be06be576d583f5cae72c79727973839b3db9ee93ec23110b51ce49a73bcbf
C21 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/card.txt | 4daf5d8e63979e17ecb98d443602a13a680d15a1d65d41c4754dd1eb7e56fca7
C22 | sha | cl613_cl417_cl612_gate/ANSWERS_CL417_CL612_QUESTIONS.md | fc597048b839c16d1ccb8fdc8302ddede81317a59a4f5c2cf669e92436936a6d
C23 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_regression/gate_blocked_by_process.obs.txt | 150c67c444649f7d88f35eee34d0e2a66aca2865dfeea61321e9e1a1c73ae1a8
```
