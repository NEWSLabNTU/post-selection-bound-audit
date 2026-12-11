一、我批准诊断回读这一项服务器动作，批准在 2026-11-07 14:00:00+08:00 前有效。

依据：回读计划草案 DIAG_READBACK_V1/DIAGNOSTIC_READBACK_PLAN_DRAFT_V1.json（45f433271ebc087c93c209ee22d7acce2bbd2e5f0d55e88bef71bd159367fc8e）、批准文本草案（bea34cb0…）、Claude 复审 PASS DIAG_READBACK_V1/CLAUDE_DIAG_READBACK_REVIEW_V1.md（3a32f6e015151db8fb66c536ccbb8a39c2d382f3f6ece56f91696d723068b562）。

我明确批准：read /proc/<pid>/environ for all same-account processes; retain task matches, counts, and only pid, comm, ppid, starttime for excluded processes；以及 read progress/progress.jsonl (2 MiB) and progress/nonfinite.json (1 MiB) as optional diagnostic bytes。

我确认：发送前已只读执行 ps -u thsxw，没有用 GPU 的另一主线任务；other_mainline_gpu_job_or_waiter_running_user_confirmed=false，running=false，五项共存字段为 null；本机保持唤醒直到收尾；read2-final-20261105-hold 继续有效；K 线没有其他真实条目在运行。

步骤（每步只做一次，不重试、不清理、不自动重连）：网络预检（无参数 rasdial 须见 NEWSLAB442，ping -n 4 10.4.42.243；全部超时就只刷新一次 VPN，再 ping 一次，仍不通即停）→ 时钟沿用有效记录（失效则按原方法测一次）→ 最终 plan 只改 status 为 READY → gate v11 全锁 init 后 open → 只对 runner v11 这一条命令申请 require_escalated，运行一次 → 先 close，再验收，再 record-result → 按 v11 规则认证终态，独立扫描三项全为 0 才 reconcile 释放占用。

回报：目标 outcome、扫描计数、result/stderr/watchdog 的 SHA，以及 progress.jsonl 和 nonfinite.json 的 SHA 与字节数、双侧时间。

二、回读完成后的本地任务（不连服务器）：复现 batch 顺序。
1. 按 formal_s6_train_v3 的实际代码路径（paired_seed(1001) → 构建模型 → measure_flops，其中 fork_rng 会恢复 RNG → batches(len(d0), 32) 每个 epoch 调用一次 torch.randperm），在 CPU 上重放 CPU 生成器，求出第 14,401–14,676 步每一步的 D0 索引。
2. 用 codec-1 provenance 中 record_ids["D0"] 的加载顺序，把索引映射成 record_id；第 14,676 步的 32 个 record_id 必须与 nonfinite.json 完全一致（顺序也一致）才算复现成功。不一致就停下，交给 Claude。
3. 把 progress.jsonl 整理成完整的时间序列（loss、裁剪前梯度范数、学习率、V0 ADE），列出梯度范数首次超过 10、100、1e4 的步数。
4. 交付 RAW_DIVERGENCE_REPLAY_PREP_V1.md 给 Claude。不改任何训练代码。
