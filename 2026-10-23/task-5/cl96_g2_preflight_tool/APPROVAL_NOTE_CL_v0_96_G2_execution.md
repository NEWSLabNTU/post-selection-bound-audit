# 批准附言 CL v0.96 G2 执行（用户 2026-10-31 14:14 原文，逐字）

批准 CL v0.96：G2 只读预检。
申请原件和绑定文件已核对一致。不改工具，按以下原文存档、派发。
绑定目录：D:\Codex\2026-10-23\task-5\cl96_g2_preflight_tool\

* G2_EXECUTION_REQUEST_DRAFT.md：2786fb0e3191d4480e5144c8f6fa1ed9a792e3c4f1a2f7676e8ba6be5c27ff67
* APPROVAL_NOTE_0001_external_unknown_exception.md：bb5724233a425459d8f19bfff8545afa8646b8a088f90f43c4b67f43d91f37d9
* DELIVERY_MANIFEST_fix1.sha256：ce0c62a416ccc0cf93a67253ac304b974827ee1b76c2518d678938e1d591feb4
* run_g2_preflight_fix1.py：8d84a1a926907795afe0db818e82fb4ec5b0af06fe194f4df71bcd00307c50d7
* remote_g2_preflight_fix1.py：a8766aa49d3c686924031c5c201b89f8ee176f031f1ebfe7515a26c5e0e4c537
* 最终 stdin：45fa09242f6bbe5474ad43926894e1d36044143e70b22212cc2d577c163496f1

新开执行会话，先核完整 SHA；任何不符就停。先不带 --confirmed 做本地预检，预期退出 5，不登记 SSH 尝试。由用户本人查看结果，并在执行会话确认其他会话、闲置终端和 VPN 状态后，才把确认原文传入 --confirmed。本条批准不能代替那次现场确认。
只允许一次只读 SSH，等待上限 7,200 秒，不与其他 SSH 并行。失败、255、超时或结果不明，保存证据、报告后停，不重试、不补查，不对远端 kill 或清理。
退出码 0 或 6 都不能单独证明证据完整。进入正常报告／例外评估前，还须核 SSH_EXIT.json：exit_code=0、unparsable_lines 为空、last_row_is_done=true、remote_completion_unknown=false。任一不满足，按结果不明处理，不套用 external 例外。
退出码 6 且上述证据完整时，按已绑定例外附言及申请 §4 逐项评估；不为取得 0 而重跑。额外未知项、任何不成立项均不豁免。load_config_candidate 的 not_executed 保持原样，不记通过。报告分开列工具原判定、部分余量检查及例外条件是否满足，不写成“四闸通过”。
完成报告后停。本批准不包含 G1、G3、部署、配置／账本修改、服务器写入或 CL94 D0。G2 结果满足例外条件，也不自动授权验收。
