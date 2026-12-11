我批准以下两项服务器动作，按顺序执行。批准有效期到 2026-11-07 08:00:00+08:00；raw 任务必须在 2026-11-06 21:30 前 open，超时就停，交给我。

依据：
- Claude E2 第二轮复审 PASS：POST_20261106_A4_NATIVE_PREP_V1/CLAUDE_A4_NATIVE_E2_FIX2_REVIEW_RESPONSE_V1.md（2192c668e080e66e14034f4d592bc85012c398867e6c96e592ab3edd06e91913）
- Claude native 草案复审（bf3daf8d…）、E1/E2 复审（a71b86b6…）、codec-1 验收（ce3ba71c…）
- 我确定的资源限额：每臂 cap 7168 MiB、36000 s、output 44 MiB、return 60 MiB

我确认：
- 从现在到 2026-11-07 08:00，另一主线没有任何动作，也没有 GPU 任务或等卡器；other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段全部为 null。
- 本机全程保持唤醒。
- read2-final-20261105-hold 继续有效。
- K 线没有其他真实条目在运行。
- GPU 按共卡规则使用：空闲 ≥ 7168+2048 MiB 才启动，不轮询，不抢占。

以下每一步只做一次，不重试、不清理、不自动重连：
1. 网络预检（不连 22 端口）：rasdial 无参数检查，输出须含 NEWSLAB442；再执行 ping -n 4 10.4.42.243，至少 1 个回复。全部超时时，只允许刷新一次（rasdial NEWSLAB442 /disconnect，再 rasdial NEWSLAB442，不带账号密码），然后 ping 一次；仍不通就记为 NOT_RUN_NETWORK_UNREACHABLE 并停止。
2. 时钟：沿用仍有效的记录；如已失效，按原方法测一次。
3. 上传 a4_native_bundle_20261106_v2（ATTEMPT1），使用 v6 动作链：先全锁 init，再 open；只对 runner v6 命令申请 require_escalated，运行一次；先 close，再验收；31 项 SHA 必须全部匹配。失败就停止。
4. raw 任务 a4_raw_task_20261106_v1（ATTEMPT1）：最终改动只允许以下几类：(b) status 改为 READY；(c) per_task 授权和投影；(d) 由 (b)(c) 机械推导出的 pin、路径和 SHA。每个变动字段都要归类，出现无法归类的字段就停止。前驱为 D0/V0 PASS、codec-1 已验收的三件产物，以及 native bundle v2 的 upload PASS。open 前再做一次第 1 步的网络预检。先全锁 init，再 open；只对 runner v6 命令申请 require_escalated，运行一次；先 close，再验收，然后 record-result。

结果处理：
- PASS：回报 checkpoint、provenance、completion 的 SHA，20 个 V0 验证点，两次 GPU 观测，峰值显存，stderr 是否走了白名单，以及双侧起止时间。
- 显存不足：保留证据后停止，交给我决定是否另批新的 raw task 条目，不重新打包。
- 失败、超时或状态未知：保留现场和 hold，交给我。

不做 output_only，不冻结 U。
