我批准重试：上传 + codec-1 任务，两项服务器动作按顺序执行，均使用新条目。批准有效期到 2026-11-07 06:00:00+08:00；codec-1 任务必须在本条消息发出后 2 小时内 open，超时就停，交给我。

依据同上次批准：Claude 共卡复审 PASS ad85dd37…、共卡设计 V2 af139cac…（fresh PASS 6c28e25e…）、A4 参数 V2 eff6ce54…（fresh PASS 84598ccf…）。上次失败的证据（bundle_v4 SSH 超时，以及 TASK_STATUS_ONLY_BLOCK_V1.json）原样保留。

我确认：从现在到 2026-11-07 06:00，另一主线没有任何动作，也没有 GPU 任务或等卡器；因此 other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段为 null。本机全程保持唤醒。read2-final-20261105-hold 继续有效。K 线没有其他真实条目在运行。GPU 按共卡规则使用。

一、本地机械重新生成
1. 静态包、request、spec、upload plan、task plan 里的包条目和根路径一律改为 a4_codec1_bundle_20261106_v5；任务条目改为 a4_codec1_task_20261106_v3。全文检查，不得残留 _v1 到 _v4 的包引用，也不得残留 task_v2。
2. 允许的语义改动只有：
   (a) 上面两个条目名和根路径的替换；
   (b) upload plan 和 task plan 的 status 改为 READY；
   (c) spec 的 status 改为 READY，per_task_user_execution_authorized=true，并加上任务专用 policy 投影；
   (d) 由 (a)–(c) 机械推导出的路径和 SHA 变化，包括 task plan 中对最终 spec、policy 投影的 pin。
3. 生成字段级 diff，把每个变化的字段标注为 (a)–(d) 之一。任何字段归不进这四类，就停止。四个清单 SHA、G1 的科学参数、H、限额、cap、训练参数、模块 SHA 一律不得改动。
4. 在 policy 副本上，用真实 gate/runner 跑一遍 upload v5，再跑 task v3，各走到注入的 SSH Popen；真实 v5 preflight 必须 PASS。全部 PASS 才继续。

二、网络预检（不连 22 端口）
1. 执行一次 rasdial 无参数检查（require_escalated），输出须包含 NEWSLAB442。
2. ping -n 4 10.4.42.243。至少 1 个回复就继续。全部超时的话，只允许做一次刷新：rasdial NEWSLAB442 /disconnect，再 rasdial NEWSLAB442（不带账号密码），然后 ping 一次。仍然全部超时就记 NOT_RUN_NETWORK_UNREACHABLE 并停止，不发起 SSH。

三、上传 a4_codec1_bundle_20261106_v5（ATTEMPT1）
时钟沿用有效记录，已失效就按原方法测一次。先全锁 init，再 open。只对 runner v3 命令申请 require_escalated，运行一次。先 close，再验收：32 项 SHA 必须全部匹配。失败就停止。

四、codec-1 任务 a4_codec1_task_20261106_v3（ATTEMPT1）
前驱为 D0、V0 的 PASS 和 bundle v5 的 upload PASS。限额 28800 s / 16777216 B / 25165824 B / cap 4096 MiB。open 之前再按第二步做一次网络预检。先全锁 init，再 open，只运行一次。先 close，再验收，最后 record-result。

结果处理：
- PASS：回报 checkpoint、provenance、completion 的 SHA，所选 epoch，两次 GPU 观测，峰值显存，以及本地和服务器两侧的起止时间。
- 显存不足、网络不可达、失败、超时或状态未知：保留现场和 hold，交给我。
不做 raw/output_only，不冻结 U。
