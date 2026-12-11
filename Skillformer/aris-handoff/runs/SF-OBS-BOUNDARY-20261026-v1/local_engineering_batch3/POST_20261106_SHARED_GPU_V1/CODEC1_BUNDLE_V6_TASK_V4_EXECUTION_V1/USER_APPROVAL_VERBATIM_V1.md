我批准以下两项服务器动作，按顺序执行。批准有效期到 2026-11-07 06:00:00+08:00；codec-1 任务必须在本条消息发出后 2 小时内 open，超时就停，交给我。

依据：
- Claude V3.2 交付复审 PASS：POST_20261106_SHARED_GPU_V1/CLAUDE_SHARED_GPU_V3_2_DELIVERY_REVIEW_RESPONSE_V1.md（b3066029f64c93bff036e12bb8e8236d50cec8e4e579b406ca7fe7083ceb6853）
- 共卡设计 V2（af139cac…）和 V3.2 增量（ea545030…），二者各自的 fresh Codex PASS（6c28e25e…、56f4fa9a…）
- A4 参数 V2（eff6ce54…）及其 fresh Codex PASS（84598ccf…）

我确认：
- 从现在到 2026-11-07 06:00，另一主线不会有任何动作，也没有 GPU 任务或等卡器在运行；因此 other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段全部为 null。
- 本机全程保持唤醒。
- read2-final-20261105-hold 继续有效。
- K 线当前没有其他真实条目在运行。
- GPU 按共卡规则使用：空闲显存 ≥ 2048+2048 MiB 才启动，不轮询，不抢占。

以下每一步只做一次，不重试、不清理、不自动重连：
1. 网络预检（不连 22 端口）：用 require_escalated 执行一次不带参数的 rasdial，输出须包含 NEWSLAB442；再执行 ping -n 4 10.4.42.243，至少收到 1 个回复。如果 ping 全部超时，只允许刷新一次：rasdial NEWSLAB442 /disconnect，再 rasdial NEWSLAB442（不带账号密码），然后再 ping 一次；仍不通就记为 NOT_RUN_NETWORK_UNREACHABLE 并停止。
2. 时钟：沿用仍在有效期内的记录；如已失效，按原方法测量一次。
3. 上传 a4_codec1_bundle_20261106_v6（ATTEMPT1）：最终 upload plan 只把 status 改为 READY；先全锁 init 再 open；只对 runner v4 命令申请 require_escalated，运行一次；先 close 再验收，31 项 SHA 必须全部匹配。上传失败就停止。
4. codec-1 任务 a4_codec1_task_20261106_v4（ATTEMPT1）：允许的最终改动只有 (b) status 改为 READY、(c) per_task 授权和投影、(d) 由 (b)(c) 机械推导出的 pin、路径和 SHA；每个变动字段都要归入其中一类，有任何字段归不进去就停止。前驱为 D0、V0 的 PASS 和 bundle v6 的 upload PASS。限额：28800 s / 16777216 B / 25165824 B / cap 2048 MiB。open 前再做一次第 1 步的网络预检。先全锁 init 再 open，只对 runner v4 命令申请 require_escalated，运行一次；先 close，再验收，然后 record-result。

结果处理：
- PASS：回报 checkpoint、provenance、completion 的 SHA，所选 epoch，两次 GPU 观测，峰值显存，以及本地和服务器两侧的起止时间。
- 显存不足：保留证据后停下，交给我决定是否另批一个新的 task 条目；不重新打包。
- 失败、超时或状态未知：保留现场和 hold，交给我。
不做 raw/output_only，不冻结 U。
