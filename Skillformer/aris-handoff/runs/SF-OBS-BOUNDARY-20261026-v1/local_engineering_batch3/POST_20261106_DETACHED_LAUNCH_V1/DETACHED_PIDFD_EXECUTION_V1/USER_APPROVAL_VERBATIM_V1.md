我批准以下三项，按顺序执行，前一项不满足就停止。批准在 2026-11-07 12:00:00+08:00 前有效。

发送前我已只读执行 ps -u thsxw：只有不用 GPU 的读盘进程，没有 GPU 任务或等卡器；other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段为 null。本机保持唤醒直到第三项握手结束（之后可以断网）。read2-final-20261105-hold 继续有效；K 线没有其他真实条目在运行。

依据：Claude 复审 POST_20261106_DETACHED_LAUNCH_V1/CLAUDE_PIDFD_COMPAT_REVIEW_V1.md（54004391f30601603c2b153ad339a99c7f8ca421dbe4fe8ed19ec080eaf5b640），以及此前扫描、C、R1 的 PASS。

一、本地 policy 处置（不连服务器）：依据上述复审第 3 节的代码路径证明，我决定将 a4_raw_diag_task_20261106_v1 的 remote_occupancy 改为 RELEASED_NEVER_STARTED_BY_CODE_PATH。修改前先存快照，修改后做机械 diff，只允许这一个字段（以及对应的依据引用字段）变化；登记到 tracker 和 AMENDMENT，并附上本条原文。该条目原有的 LAUNCH_REFUSED 记录和全部证据保留不动。

二、上传诊断静态包 a4_raw_diag_bundle_20261106_v2：plan 草案 PIDFD_DRAFTS_V1/DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V3.json（29f42bc577215c9f6ba3b19133d6f1da986c2db03a2e82473fa14bdd5c5e53d1），120 s / 2 MiB，38 项 SHA 必须全部匹配。

三、脱离式启动诊断 raw a4_raw_diag_task_20261106_v2：plan 草案 PIDFD_DRAFTS_V1/DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V3.json（7f915958aa211e0e6d0dd6daeb61117c87f0b939c476576aad11ca444258c9b6），diagnostic_observation=true，cap 7168 MiB（启动要求空闲 ≥ 9216 MiB），36000 s，output 44 MiB，return 60 MiB。握手最长 300 s：RUNNING 记为 LAUNCHED；显存不足按 exit 3 记为 GPU_INSUFFICIENT 并停止；超时或回包丢失记为 LAUNCH_UNKNOWN 并保留占用。诊断结果不参与 U，也不解锁 output_only；之后的诊断回读另行批准。

二、三两项的通用规则：先做网络预检（不连 22 端口）——无参数 rasdial 须看到 NEWSLAB442，再 ping -n 4 10.4.42.243；全部超时时只允许刷新一次 VPN（rasdial NEWSLAB442 /disconnect 后 rasdial NEWSLAB442，不带账号密码），再 ping 一次，仍不通就停。时钟沿用有效记录，失效则按原方法测一次。最终 plan 只做草案允许的改动（status 改为 READY；launch 另含 spec READY、per_task 授权、任务投影，以及由此机械推导的 pin、路径和 SHA）。全锁 init 后 open，只对 runner v11 命令申请 require_escalated，运行一次；先 close 再验收，然后 record-result。不重试、不清理、不自动重连。

回报：第一项的 diff 和快照 SHA；第二项的 38 项结果；第三项的 marker、startup 观测和占用状态；各项的双侧时间。
