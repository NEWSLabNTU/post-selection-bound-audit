我批准 codec-1 静态包上传这一项服务器动作，仅限下面的范围，2026-11-06 23:59:59+08:00 前有效。

依据：
- 上传批准草案 CODEC1_UPLOAD_APPROVAL_REQUEST_V1_DRAFT.md
- upload plan 草案 LAUNCH_BOUND_V1/G3_CODEC1_UPLOAD_PLAN_V2_BOUND_DRAFT_V1.json（b9e1ffee4698aff8e508e91b97ea583c780e9242f30ae345968f818419bfe147）
- Claude 复审 PASS：CLAUDE_A4_CODEC1_LAUNCH_PREP_REVIEW_RESPONSE_V1.md（2aebeef2a0b76ba479410ae5e63087387f911b977464a88bda4f8bb83d33ba5d）

我确认：
- 另一主线今天没有动作，未来至少 60 分钟内也不会在服务器上有新动作；running=false，五项共存字段全为 null。
- 本机保持唤醒，直到这次动作收尾。
- read2-final-20261105-hold 继续有效，本次不释放。
- K 线当前没有其他真实条目在运行。

执行步骤（各步只做一次，不重试、不清理、不自动重连）：
1. VPN：用 require_escalated 运行一次无参数 rasdial，输出须包含 NEWSLAB442。若不包含，只允许执行一次 rasdial NEWSLAB442（不带任何账号或密码），再检查一次；仍不通就记为 NOT_RUN_VPN_UNAVAILABLE 并停止。
2. 时钟：沿用仍在有效期内的时钟记录；若已失效，用已复审的 clock runner v8 按原方法测一次，远端只执行 /usr/bin/date -u +%s.%N。不合格就停止。
3. 把 upload plan 草案另存为最终 plan，只改四处：status=READY_FOR_SEPARATE_USER_APPROVAL、action_seconds=120、return_bytes=2097152、output_bytes=null，然后重算 SHA。批准 JSON 绑定最终 plan SHA、上述依据、本条原文、时钟和 VPN 证据。
4. 用 gate v2 对条目 a4_codec1_bundle_20261106_v1（ATTEMPT1）先全锁 init，再 open。
5. 只对 runner v2 这一条命令申请 require_escalated，运行一次。
6. 返回后先 close，再读证据，最后 record-result。只有 32 项 SHA 全部一一匹配，才登记 PASS。

结果处理：
- PASS：回报本地和服务器两侧的起止时间、上行 payload 与下行封套的字节数，以及据此估算的吞吐。
- 失败或状态不确定：保留现场和 hold，交给我决定。

本次不做 GPU 查询，不启动 codec-1 任务；codec-1 任务另行批准。
