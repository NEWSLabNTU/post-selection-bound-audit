我批准 V0 角色汇总这一项服务器动作，范围只限下面列出的步骤，批准在 2026-11-06 23:59:59+08:00 前有效。

依据：
- V0 plan 草案 G3_B1_DRAFTS_V2/AGGREGATE_V0_PLAN_V2_DRAFT.json（5ae0308ddec55df7d607541afe9b51d41efa6a765da4533eaf8733a1f369296e）
- V0 finalizer request（5d60b433a923c0ad0701285c53c0781cf3bb0b9de9a56ef9392f1bb93522f566）
- Claude 复审 PASS：POST_20261106_A4_PARAM_DECISION_V1/CLAUDE_D0_RESULT_AND_V0_APPROVAL_REVIEW_V1.md（25793ace5b509fc62057aa42a6639c70838426c6489a3eb6b2226812a880bc23）
- 沿用 D0 批准时的 fresh Codex 参数决定 V2 审查 PASS（84598ccf…）

我确认：
- 另一主线今天没有动作，未来至少 120 分钟内也不会在服务器上有新动作；running=false，五项共存字段全为 null。
- 本机保持唤醒，直到这次动作收尾。
- read2-final-20261105-hold 继续有效，本次不释放。
- K 线目前没有其他真实条目在运行。

执行步骤（每一步只做一次，不重试、不清理、不自动重连）：
1. VPN：先以 require_escalated 运行无参数 rasdial，输出中须出现 NEWSLAB442。如果没有出现，只允许执行一次 rasdial NEWSLAB442（不带任何账号或密码），然后再检查一次；仍然不通，就记 NOT_RUN_VPN_UNAVAILABLE 并停止。
2. 时钟：D0 那次的时钟测量如果仍在有效期内，直接沿用；否则用已复审的 clock runner v8 按原方法测量一次，远端只执行 /usr/bin/date -u +%s.%N。测量不合格就停止。
3. 将 V0 plan 草案另存为最终 plan，只改以下四项：status=READY_FOR_SEPARATE_USER_APPROVAL、action_seconds=1800、return_bytes=2097152、output_bytes=null，然后重算 SHA。批准 JSON 须绑定最终 plan 的 SHA、上述依据、本条原文，以及时钟和 VPN 证据。
4. 用 gate v2 对条目 a4_roles_v0_20261106_v1（ATTEMPT1）先全锁 init，再 open。
5. 只对 runner v2 这一条命令申请 require_escalated，运行一次。
6. 返回后先 close，再读证据，最后 record-result。

结果处理：
- PASS：回报实际的 V0 inputs/targets 清单 SHA（预期为 611ac7f0… / c2ffb3d8…；应为 133 个父日志、78,437 条），以及本地和服务器两侧的起止时间、回传字节数。
- 失败、超时或状态未知：保留现场，保留 hold，交给我决定。

本次不做上传、GPU 查询或 A4，这些都要另行批准。
