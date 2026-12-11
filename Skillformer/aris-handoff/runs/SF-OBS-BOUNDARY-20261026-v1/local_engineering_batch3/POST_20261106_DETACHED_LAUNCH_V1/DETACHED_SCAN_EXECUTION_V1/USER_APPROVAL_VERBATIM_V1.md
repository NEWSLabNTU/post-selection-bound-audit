我批准以下三项服务器动作，按顺序执行。批准在 2026-11-07 12:00:00+08:00 前有效。前一项不满足条件就停止，不进入下一项。

发送前我已只读执行 ps -u thsxw：另一主线只有不用 GPU 的读盘进程（如 CL98 serve、CL106 repack），没有 GPU 任务或等卡器；other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段为 null。本机保持唤醒直到第三项握手结束（之后可以断网）。read2-final-20261105-hold 继续有效。K 线没有其他真实条目在运行。

依据：Claude 复审 PASS POST_20261106_DETACHED_LAUNCH_V1/CLAUDE_DETACHED_SCAN_REVIEW_V1.md（d063fb8b4c14cd060a52a36570c5e7877b5b04d7861a563cefa49b842a431cfb），以及此前 C、R1 的 PASS（90298864…、f0751b98…）。

通用规则：每项先做网络预检（不连 22 端口）——执行一次无参数 rasdial，须看到 NEWSLAB442，再 ping -n 4 10.4.42.243；全部超时时只允许刷新一次 VPN（rasdial NEWSLAB442 /disconnect 后 rasdial NEWSLAB442，不带账号密码），再 ping 一次；仍不通就停。时钟沿用有效记录，失效就按原方法测一次。最终 plan 只把 status 改为 READY（launch 另按草案允许的改动：spec READY、per_task 授权、任务投影，以及随之机械推导的 pin、路径、SHA）。全锁 init 后 open，只对 runner v10 命令申请 require_escalated，运行一次；先 close 再验收，然后 record-result。不重试、不清理、不自动重连。

一、旧 raw 第二次只读回读：a4_raw_legacy_readback_20261106_v2，plan 草案 SCAN_DRAFTS_V1/LEGACY_READBACK_PLAN_DRAFT_V2.json（b9387d7eecf72f4db2f062e0d68d84b1e73957a0ec86fa09b428da2bdbd5113a）。我明确批准的读取范围为：read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes。只有在 completion 缺失、stderr 末行为 bounded_call 失败、扫描的命中/不可读/未知三项全为零时，才以 FAILED_CONFIRMED_BY_READBACK reconcile，解除旧 raw 占用；否则停止并交给我。

二、诊断静态包上传：plan 草案 SCAN_DRAFTS_V1/DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V2.json（540c52994b73820538e3f92115e9fdd269033fa4191b08f7d700c989f2f99830），120 s / 2 MiB，38 项 SHA 必须全部匹配，否则停止。

三、诊断 raw 脱离式 launch：plan 草案 SCAN_DRAFTS_V1/DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V2.json（7be6c9825ac0deb9341bfdfa19bee923b7921fe2681349b0376d5010203d3a61），条目 a4_raw_diag_task_20261106_v1，diagnostic_observation=true。cap 7168 MiB（启动需空闲 ≥ 9216 MiB），36000 s，output 44 MiB，return 60 MiB。只在第一项已 reconcile、第二项 PASS 后执行。握手最长 300 s：RUNNING 登记为 LAUNCHED；显存不足按 exit 3 登记 GPU_INSUFFICIENT 并停止；超时或回包丢失登记为 LAUNCH_UNKNOWN 并保留占用。诊断结果不参与 U，也不解锁 output_only。之后的诊断回读另行批准。

回报：每项的结论、扫描计数、关键 SHA、双侧时间；launch 还要回报 marker、startup 观测和占用状态。
