一、我批准旧 raw 的单次只读回读（服务器动作），批准在 2026-11-07 08:00:00+08:00 前有效。

依据：
- 回读草案 R1_DRAFTS_V1/LEGACY_READBACK_PLAN_DRAFT_V1.json（6ed49e5ea9cf29e8d3349ecc91b99bb61e1aef074b08cc52ce2a704c8c403fd1）
- 批准文本草案 LEGACY_READBACK_APPROVAL_REQUEST_DRAFT_V1.md（ab92b15d…）
- Claude 复审 PASS：POST_20261106_DETACHED_LAUNCH_V1/CLAUDE_DETACHED_R1_AND_DRAFTS_REVIEW_V1.md（f0751b9804f1e2eac3f029c152a801f9ba3cc7f1083568834e2e04bf72147ce5）及 CLAUDE_DETACHED_LAUNCH_DELIVERY_REVIEW_V1.md（90298864…）

我明确批准进程识别范围：read /proc/<pid>/environ for all same-account processes; retain only task matches and counts。

我确认：另一主线到 2026-11-07 08:00 都没有任何动作，没有 GPU 任务或等卡器；running=false，五项共存字段为 null；本机保持唤醒直到收尾；read2-final-20261105-hold 继续有效；K 线没有其他真实条目在运行。

步骤（各一次，不重试、不清理、不自动重连）：
1. 网络预检（不连 22 端口）：执行一次无参数 rasdial，输出须含 NEWSLAB442；执行一次 ping -n 4 10.4.42.243。如果全部超时，只允许刷新一次（rasdial NEWSLAB442 /disconnect，再 rasdial NEWSLAB442，不带账号密码），然后 ping 一次；仍不通就停。
2. 时钟：沿用仍有效的时钟记录；已失效就按原方法测一次。
3. 最终 plan 只把草案的 status 改为 READY。用 gate v9 对 a4_raw_legacy_readback_20261106_v1（ATTEMPT1）全锁 init，再 open；只对 runner v9 命令申请 require_escalated，运行一次；先 close，再验收，然后 record-result。
4. 只有同时满足 completion 缺失、stderr 最后一行为 bounded_call 失败、进程扫描三项全为零，才以 FAILED_CONFIRMED_BY_READBACK 做 reconcile，解除旧 raw 的占用。原 FAILED_NO_RETRY 和全部历史证据保留，拿不到的字段留空。结果为 UNRESOLVED 或传输失败时，保留占用，交给我。
5. 回报：认证结论、扫描计数、取回的 stderr/GPU 观测 SHA，以及双侧时间。