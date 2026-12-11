我批准以下两项服务器动作，按顺序执行。批准有效期到 2026-11-07 02:00:00+08:00；codec-1 任务必须在 2026-11-06 17:30 前 open，否则停下，交给我决定。

依据：
- Claude 共卡交付复审 PASS：POST_20261106_SHARED_GPU_V1/CLAUDE_SHARED_GPU_DELIVERY_REVIEW_RESPONSE_V1.md（ad85dd376b1cd63b7d04d5f4ff95f058bfa3451c20a68a514727743e2bd6982e）
- 共卡设计 V2（af139cac…），以及 fresh Codex 设计审查 PASS（6c28e25e…）
- A4 参数决定 V2（eff6ce54…），以及 fresh Codex PASS（84598ccf…）

我确认：
- 从现在到 2026-11-07 02:00，另一主线没有任何动作：既没有 GPU 任务，也没有等卡器。因此 other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段全部为 null。
- 本机全程保持唤醒，直到任务收尾。
- read2-final-20261105-hold 继续有效，本次不释放。
- K 线当前没有其他真实条目在运行。
- GPU 是实验室共用卡，按共卡规则使用：空闲显存 ≥ 4096+2048 MiB 才启动，不足就 exit 3，不轮询，也不抢占别人。

以下每一步只做一次，不重试、不清理、不自动重连：
1. VPN：用 require_escalated 执行一次不带参数的 rasdial，输出须包含 NEWSLAB442。若没有，只允许执行一次 rasdial NEWSLAB442（不带账号密码），再查一次；仍不通就记为 NOT_RUN_VPN_UNAVAILABLE，然后停止。
2. 时钟：沿用仍在有效期内的记录；若已失效，用 clock runner v8 测一次，远端只执行 /usr/bin/date -u +%s.%N；不合格就停止。
3. 上传 a4_codec1_bundle_20261106_v4（ATTEMPT1）：最终 plan 相对草案只改 status；先全锁 init，再 open；只对 runner v3 命令申请 require_escalated，运行一次；先 close，再验收；32 项 SHA 必须一一匹配。上传失败就停止。
4. codec-1 任务 a4_codec1_task_20261106_v2（ATTEMPT1）：最终 spec 相对草案只改三处：status 改为 READY、per_task_user_execution_authorized 改为 true、加任务专用的 policy 投影 pin；task plan 只改 status。字段级 diff 一旦出现其他改动就停止。前驱条件：D0、V0 的 PASS，以及 bundle v4 的 upload PASS。限额为 28800 s / 16777216 B / 25165824 B / 显存上限 4096 MiB。先全锁 init，再 open；只对 runner v3 命令申请 require_escalated，运行一次；先 close，再验收，然后 record-result。

结果处理：
- PASS：回报 checkpoint、provenance、completion 的 SHA，所选 epoch，两次 GPU 观测，峰值显存，以及本地和服务器两侧的起止时间。
- 显存不足（exit 3）、失败、超时或状态未知：保留现场和 hold，交给我。
不做 raw 和 output_only，不冻结 U。
