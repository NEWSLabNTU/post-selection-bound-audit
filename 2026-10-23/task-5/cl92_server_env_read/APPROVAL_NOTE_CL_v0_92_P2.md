# 批准附言 CL v0.92 P2（用户 2026-10-31 12:45 原文，逐字）

本附言优先；未修改部分继续遵守 `APPROVAL_NOTE_CL_v0_92_P1_fix4.md`（b1444ee1ccfbe6e1cfc4370cb0a9027435d655ab25824cd8a79d29635768c270）及更早附言与提示 `PROMPT_CL_v0_92_server_env_readonly.md`（2633a71b84ad343b262eb0c9769e669e295fdcd0759b7ab83a58fa0c4cd7a22a）。

---

批准 CL v0.92：服务器环境只读读取（变体 A）
fix4 的 108 项清单、工具差异和分阶段证据已核。本次仅授权以下版本的一次 P2 SSH 及随后 P3 报告。
绑定：

* runner：D:\Codex\2026-10-23\task-5\cl92_server_env_read\tool_fix4\run_env_read.py
* runner SHA：24a067aa43a20bbd2f1a1fca01ee49fd414fb67ef97ea8c41c21a1c622e4b4c8
* A stdin：同目录 stdin_metadata_only.py
* stdin SHA：b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b
* fix4 清单 SHA：c5b1d9498ec33ad48ccbaf4b857336af9b50dbee77b8f550e638a95a31597a6c

执行条件：

1. 新开执行会话，先核完整 SHA。仅使用 fix4 runner，保持其绑定解释器及 -B -I -S - 参数；所有旧 runner 和变体 B 均不授权。
2. CL90 P2 已交报告，可按“已结束”使用相应前置开关，不是豁免顺序。
3. 先运行不带 --confirmed 的本地预检，不建立 SSH 尝试。由你本人在执行会话看过结果后，确认 VPN、其他会话及闲置终端已处理，再传入这次确认原文。不得把本批准当作会前状态已确认；本次 SSH 不与其他 SSH 并行。
4. 只尝试一次，沿用 900 秒超时。失败、255、超时、缺终态或结果不明，保存已有证据并报告后停，不重试、不补查。超时须注明“远端完成状态未知”，不得推定远端已退出。

报告边界：

* purelib 失配或链接被拒，按现有代码记 unchecked，接受相应信息缺失；不得现场放宽、换解释器或修改载荷。
* P3 逐项汇总，不以 rc 0 或 done:ok 代替读取完整性。
* sys.path 标为本次 -S 解释器路径；元数据不等于实际导入版本。prefix 等读数只提供原因线索，不能据此单独确认 pyvenv.cfg。
* 启动测试结论限于已测范围，不宣称所有启动调用均已审查。

成功完成 P2 后交 P3 报告并停。不授权部署、安装、清理、训练、验收或第二次 SSH。CL96 G2 仍未批准。
