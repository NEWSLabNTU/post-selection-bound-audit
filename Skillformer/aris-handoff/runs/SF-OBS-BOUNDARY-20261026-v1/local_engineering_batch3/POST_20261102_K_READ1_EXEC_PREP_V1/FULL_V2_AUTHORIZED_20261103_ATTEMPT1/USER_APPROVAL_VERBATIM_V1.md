d0b09 已经收尾，K 线禁令解除。Claude 对读取一执行链 v4 的复审结论是 PASS（POST_20261102_K_READ1_EXEC_PREP_V1/CLAUDE_READ1_V4_REVIEW_RESPONSE_V1.md，SHA-256 `d0a4f60ece7e885c9fb671062bbb056f6402bf7de26bb0e20c57b4ba43877648`），请登记到 tracker。

我批准按 `READ1_FULL_V2_EXECUTION_REQUEST_V4.md`（`ab9fe1da819716d47eb57989c3ece7876a3aa7e10a2088b8b527e4d4cc8fabbd`）依次执行全量读取一的两个动作：

1. **upload**：plan 用 FULL_V2_V4/full_v2_upload_plan_v4.json（`9c3291a94f6dfd844db1e3c7286035bb0379a8f81653c4c29bf623dd0b47631c`），条目 `k_read1_fv2up`。在真实 policy 上全锁 init 之后再 open。gate 用 `k_read1_gate_v4.py`（`2e0f3c92…6723`），runner 用 `k_read1_runner_v4.py`（`862cf4e8…3f74`）。runner 只运行一次，返回后先 close，读证据，record-result。审批里 `expires_at=2026-11-03T14:40:00+08:00`，`server_expires_at=2026-11-03T14:35:58+08:00`。
2. **read**：只有 upload 登记为 PASS 后才能做。plan 用 FULL_V2_V4/full_v2_read_plan_v4.json（`4ab39c64044045e25b9d47237cca0f948f97ea3ef73c5946c01a9e2132829bcc`），条目 `k_read1_fv2rd`。同样全锁 init 后 open，runner 只运行一次，返回后先 close，读证据并核对 D2 与 certificate，最后 record-result。审批里 `expires_at=2026-11-03T17:30:00+08:00`，`server_expires_at=2026-11-03T17:25:58+08:00`。runner 必须在 **15:20 之前启动**，过了这个时间就不要启动。
3. **两个审批 JSON 的共同字段**：`running=false`，五项共存字段全部为 null；`review_status="PASS"`，`review_response_sha256` 填上面 v4 复审的 SHA；`clock_measurement` 填 t8c1102b 的 `clock_measurement.json`（`58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4`）；另一主线确认分钟数填 120。
4. **我确认**：另一主线在 18:50 之前不会启动新的 preflight 或 launch；occupancy window 是 `k-read1-full-hold-20261103`，由我担保，目前没有释放；VPN 已连接，本机保持唤醒。
5. **VPN**：每个动作 open 之前，都按 `D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md` 只对不带参数的 `rasdial` 申请 `require_escalated`。输出里有 NEWSLAB442 才继续，没有就停下来告诉我。
6. **提权与范围**：只对两条 runner 命令分别申请 `require_escalated`，并写方法记录。只读 spec 里的 3,295 个 DB 分片，只在 `k_read1_20261102_full_v2` 目录里写文件。不读 B，不用 GPU，不碰另一主线的任何路径。记录本地和服务器两侧的起止时间。
7. **结果处理**：
   - exit 0 且 D2 与 certificate 匹配：登记 PASS，先登记再释放 hold；
   - exit 3（缺 pose）或 exit 4（D2 网格不符）：如实登记，hold 照常释放，把明细交给我，不继续往下做；
   - 失败、超时或状态未知：hold 保留，等我决定。
8. 本批准不包括读取二、K、A4 或训练。
