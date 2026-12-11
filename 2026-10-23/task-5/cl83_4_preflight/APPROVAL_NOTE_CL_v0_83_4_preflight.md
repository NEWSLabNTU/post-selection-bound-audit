# 批准附言：CL v0.83.4 只读预检（preflight 模式，一次 SSH；不部署、不启动）

批准时间：2026-10-30 08:07（UTC+08:00）。批准人：用户（研究负责人）。绑定对象：`cl83_4_preflight\PROMPT_CL_v0_83_4_preflight.md`，SHA-256 `95bc2a8a486027d28c665cac414985623430d766ca652125b524e1bfdb5932c8`（5,562 B）。

本附言与提示一起保存和绑定；附言与提示冲突处以附言为准。执行方不得静默改动原提示；交付时列明提示、附言与实际运行的对应关系；有无法落实的条件就报告具体阻点，不现场放宽。本次只批准一次只读 preflight；阶段 C（launch）未批准。

## 用户原文（逐字）

批准 CL v0.83.4 只读预检：preflight

## 审查方附注（非用户原文；只作定位；与上文冲突以上文为准）

- 用户本次只给出授权行，未附其他条件。执行要求以提示 95bc2a8a… 全文为准；提示中引用的 `cl83_3_stage_b\APPROVAL_NOTE_CL_v0_83_3_stage_B.md`（6ba7c266…）里的会前确认方式、VPN 一项的分量与「不处理任何进程」等要求，以及 `cl83_4_c2_tools\APPROVAL_NOTE_CL_v0_83_4.md`（3d07b214…）中用户 2026-10-29 23:26 定下的顺序（v0.83.4 只读 preflight → 审阅结果 → 阶段 C launch；preflight 即使全部通过，launch 仍重新检查全部判据，不复用旧结论），对本次继续有效。
- 会前确认（同 v0.83.3 阶段 B 的做法；用户 10/29 22:22 说明其不预先代写「已完成」，确认在执行会话中、紧挨 SSH 之前给出）：执行方完成提示 §0 的全部本地核验后，只读列出本机与服务器连接相关的进程（不发出任何网络连接，不结束或改动任何进程），交给用户，并请用户在该会话中确认 (a) 其他 SSH / 项目会话、tmux 与空闲 shell 已处理，(b) VPN 当前可用。得到用户在该会话中的明确确认后才运行；未得到确认就停在 SSH 之前并报告。该确认不是新的批准，无需另一条同范围批准。服务器上的残留进程仍由远端进程扫描客观复核。
- 运行命令（来自 `cl83_4_c2_tools\REPORT.md` §4.1，37d7f214c5b7d99e31be7d002c8bbd27eb14e30e63a9cde2d1d588282896abca）：在 `D:\Codex\2026-10-23\task-5\cl83_4_c2_tools` 下执行 `python -B run_c2_v4_1.py preflight "批准 CL v0.83.4 只读预检：preflight"`。授权行即用户原文（不含书名号）。
- 附言保存时（2026-10-30 08:08）审查方只读核对：提示 SHA 95bc2a8a… 与两个工具 SHA（runner fd62e9ab…、remote f5b7dc5f…）未变；`cl83_4_c2_tools\evidence\` 下无 `preflight\`、`launch\` 尝试目录；`cl83_2_c2_tools\evidence\`、`cl83_3_c2_tools\evidence\` 下各仍只有 `deploy\attempt_01`。本次为 v0.83.4 的第 1 次 preflight。
