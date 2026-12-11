我批准 D0 角色汇总这一项服务器动作，范围只限下面列出的步骤，批准在 2026-11-06 23:59:59+08:00 前有效。

依据：
- 批准文本草案 D0_ROLE_AGGREGATION_APPROVAL_REQUEST_V2_DRAFT.md（ce3a6adbaa25432509d2f46208ef108e53c55ef97b28e3727b25d410de446a4b）
- Claude 复审 PASS：CLAUDE_D0_AGGREGATION_APPROVAL_REVIEW_RESPONSE_V1.md（4b400c813f012c455bda36146b268fd418933e4829600ad86994ae8aae1c19ae）
- fresh Codex 参数决定 V2 审查 PASS：84598ccfc22ab103f3d442b15277ece1e2b25982e72567a508b516ba89c34a02

我确认以下事实：
- 另一主线今天没有动作，未来至少 120 分钟内不会在服务器上有新动作；running=false，五项共存字段全部为 null。
- 本机保持唤醒，直到这次动作收尾。
- read2-final-20261105-hold 继续有效，本次不释放。
- K 线目前没有其他真实条目处于运行中，K 互斥已释放。

执行步骤（每一步只做一次，不重试、不清理、不自动重连）：
1. VPN：在宿主机上以 require_escalated 运行一次不带参数的 rasdial，输出中必须出现 NEWSLAB442。如果没有出现，只允许执行一次 rasdial NEWSLAB442（不带任何账号或密码），然后再检查一次；仍然不通，就记为 NOT_RUN_VPN_UNAVAILABLE，停止。
2. 时钟：用已复审的 clock runner v8，按 kbr1106a 的方法做一次新的时钟测量，远端唯一命令为 /usr/bin/date -u +%s.%N。测量结果不合格就停止。
3. 定稿 plan：把 G3_B1_DRAFTS_V2/AGGREGATE_D0_PLAN_V2_DRAFT.json 另存为最终 plan，只改四处：status=READY_FOR_SEPARATE_USER_APPROVAL，action_seconds=1800，return_bytes=2097152，output_bytes=null。重新计算 SHA。批准 JSON 绑定最终 plan 的 SHA、上面三份文件的 SHA、本条原文、新的时钟测量和 VPN 证据。
4. 用 gate v2 对条目 a4_roles_d0_20261106_v1（ATTEMPT1）全锁 init，再 open。
5. 只对这条命令申请 require_escalated，并且只运行一次：
   python.exe -I -B <runner_v2绝对路径> --policy <真实policy> --plan <最终D0 plan> --plan-sha256 <最终SHA>
6. runner 返回后，先 close，再读证据，然后 record-result。

结果处理：
- PASS：回报实际的 D0 inputs/targets manifest SHA（预计为 0dfa31ca… / 7599810f…）、本地和服务器两侧的起止时间、回传字节数。
- 失败、超时或状态未知：保留现场，保留 hold，交给我决定。
不做 V0 汇总、上传、GPU 查询或 A4，这些都要另行批准。
