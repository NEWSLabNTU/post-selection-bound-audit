# Ledger excerpt for CL610 r2

Verbatim from the reviewers' hypothesis-and-reasoning ledger (Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`, exported 2026-11-23 about 19:3x UTC+08:00): for each entry the packet cites, its heading line and only the bullet(s) cited. Export escapes removed; wording unchanged. Other bullets of these entries are left out because they concern other lines of work or record reviewer recommendations not cited by the packet.

2026-11-22 20:49 CL471 补充 06 把关与裁定；CL417 状态把关与补充 09（cl508_cl471_s06_gate\GATE_CL471_S06_AND_RULINGS.md b755f6cc…；cl509_cl417_s09\PROMPT_CL417_SUPPLEMENT_09.md 7c9b2104…；均待用户发出）
- CL417（执行方 20:40 自查，原始输出已核）：M_X v2 在 130,873／413,700 步（31.6%），31 个完整检查点，0 个非有限 loss，步速全程 0.62 秒、最近 0.75 秒；预计 M_X 11-24 20:00 前后、M_Y 11-27 17:00 前后结束（执行方估计，比 11-21 的估计晚约半天到一天）。监视 v3 第 260–274 行确实在 M_X 任何终态（含失败）下都会启动 M_Y（已核代码）。
- CL417 裁定（补充 09）：立刻停监视 v3（先证明 M_X 不依赖它，只对监视进程发一次 TERM）；做只在 M_X 成功完成时才启动 M_Y 的 v4，演练后交 SHA 审定；写更正说明；运行器停用；/home 上 8 个根的副本不删。下一个任务号 cl510。

2026-11-22 22:39 用户追问 CL417 初始权重：测不出来怎么办、对论文的影响、为什么现在才发现（cl521 SUPPLEMENT_CL417_INITIAL_WEIGHTS_MEASUREMENT.md c41b01ce…）
- 根因在我：11-20 冻结设计第 5.3 节写“另核实际初始化”时，我没有按入口代码走一遍这件事怎么核；M_X 启动派发也没有启动核对。正式流程不存初始权重，训练一开始实际权重就没了。今天 22:33 才从执行方报告得知，同一轮告知用户。

2026-11-23 14:28 CL471：解除 r5 定稿、不做 r6、工程冻结；放行前走查分给新会话。文件：cl583_cl471_r5_final\RULING_CL471_R5_FINAL_NO_R6.md（4de33821）；cl584_cl471_handoff\HANDOFF_CL471_PRERELEASE_WALK_2026-11-23_1426.md（d31d1ee0）、PROMPT_NEW_REVIEWER_SESSION_CL471.md（ca4c6f59）
- CL417：用户转来执行方已收到 CL582，安装器未放行，14:19 M_X 240,570 步（执行方读数）。主会话仍欠读 CL417 第 4 步余下文件。

2026-11-23 14:38 CL417：补读完成，M_Y 安装器放行文件已写好、待用户决定是否发送。文件：cl585_cl417_my_release\RELEASE_CL417_MY_INSTALLER.md（00d3b8e1）、NOTES_FULL_READ_CL417_STEP4_part3.md（98b4140c）
- 设计 5.3 的审查方建议（待用户确认，CL526 第 5 行写明由用户在结果回来后确认）：以 11-22 三份配置的 CPU 重建（54 项全过，初始状态摘要两两相同）、M_X 任务环境无 CPU 分派变量（13:59 查询）、M_Y 启动前 6b 步的探测与重建作为满足；论文披露“未实测初始权重，M_X 启动时的分派与今日相同是推断”。被否的做法：重训 M_X 以保存初始权重。

2026-11-23 14:51 CL417：用户拒绝在未读完时裁定，并要求 5.3 拿更强的实验结论而非让步。文件：cl587_cl417_mx_replication\DISPATCH_CL417_MX_REPLICATION_CHECK.md（af822036）、SEALED_JUDGEMENT_CL417_REPLICATION.md（47833680）
- 审查方错误：14:38 的放行文件（cl585，00d3b8e1）在自己列着未读文件时递给用户，并替用户论证可以不读；其中 5.3 一段是以推导代替证据。该文件未发出，作废。

2026-11-23 19:10 用户拒绝以推断代替初始权重的实测（19:05–19:07）；cl601 放行文件作废（未发）；补救派发 DISPATCH_CL417_INIT_CAPTURE_REPLAY.md（cl602，7c0b32d3）
- 用户原话要点：不会因为审查方的工作失误而对实验结果和论文结论让步；必须想办法补救，不能把失误的后果交给他承担。
