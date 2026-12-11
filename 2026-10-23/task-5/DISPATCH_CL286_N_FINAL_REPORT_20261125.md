# CL286 原执行会话 · 全规模合成 N 演练正式验收报告
Tier 1 - 报告若错认代次或漏列反例会误导下次裁定；从已取回的同一运行原件复核。[C01][C03][C04]
Action: none

收件为 Codex 原会话 01a1f36e-a5a2-7350-bebc-94cd46eba177。CL635 active / v4。任务是交付 CL579d 第 6 节原定报告，由统筹独立签收。仅本地整理；运行窗口、批准文件和旧命令均只作历史证据。本次远端请求、计算尝试、GPU 和 API 预算均为零。[C01][C02][C05][C06]

## 起步与边界
项目根 T5 = D:/Codex/2026-10-23/task-5。先读 research-core、本件、同目录匹配 CLAIMS 与 C05。验证本件摘要与回执末行 PASS，再按 C01–C04 核对原裁定、计划、运行身份及矛盾项。允许读取这些文件及其逐项指向的本次 N 合成证据。定向列名限于 cl286_noise_controls_execution/amendment04_revision09_cl579a_n_r2c/n_resume_records_cl579a 本次 N 的 invocation、stages、C04 内 comparison_evidence 指向的已取回目录，以及 cl286_noise_controls_execution/cl579d_launch_records/records；只选本次 run 的计划/摘要、阶段、决定、返回观察、停止、守卫、退出和比较记录。工具审计只取原会话工具调用元数据。禁止从 T5 或项目父目录递归探索（包括文件名），禁止打开真实 H5、真值、留出、封存判断或正式访问日志；用运行时保存的前后证明。保留所有原件。没有 SSH 依赖。[C01][C03][C04][C05]

## 逐项验收
以 C03 已冻结行和 C01 §6 为准。报告每项给出实际观察、证据路径/字段/时间、原断言及行号、对应单字段反例为何会失败、判定和缺口。区分实跑反例和计划中的反例说明。数字从原件读取，缺项记 UNKNOWN，矛盾记出两份原件，按 v4 停受影响结论。禁止为了补证重放、续跑、改阈值或重开访问。[C01][C03][C05]

- P1：第 1 代 C1 的 ack_timeout，按序列出 A1/A2/A3/B1/C1 的回执及 C1 应答状态，区分故意断点和桌面连接异常。[C01][C03]
- P2：两代同一 run，核第 2 代终态及 15 个角色的完成/应答，对齐每次控制端返回后的预期和观察。区分服务器完成、结果写出、桌面退出和后来 SSH 超时的时间及证据来源。[C01][C03][C04]
- P3：分列两个反例各自的触发、拒绝、应答/RPC、intent 次数和现场证据，防止重复或漏拒绝。[C01][C03]
- P4：按原计划逐种子列期望与观察，涵盖原始切片、归约值、抽取数量、P32 与 NPZ 字节，解释比较覆盖和原生结果明列的局限。[C01][C03][C04]
- P5：以原回执核正式访问日志前后摘要及最后编号；注明编号是直接测得还是根据相同字节推出。[C01][C03]
- P6：列真实 H5 打开次数的守卫范围、准备/运行记录、是否出现拒绝。明确可支持的表述及观测边界。本轮只裁定合成演练，正式真值阶段另审。[C01][C03][C04]

## 一次交付
在 T5/cl286_noise_controls_execution/N_FINAL_REPORT_20261125/ 新建 REPORT_CL286_N_FINAL.md、相邻 CLAIMS 回执及 SHA256SUMS.txt；目录或文件已占用则用新修订名，保留原件。报告须含 C01 §6 八项：原计划和摘要登记时间（与首次执行比对）；P1–P6；含长路径停止、恢复及计划断点的时间线；全部 decision_*.json 和 controller_post_*.json 按代和调用列清单；C04 全文（允许同包逐字附件，正文给路径及 SHA）；逐结论前提文件、生成来源和未读/缺失项；依 v4 的破坏性命令与范围扫描，列扫描区间和实际异常处置；交付摘要清单。已有扫描或证明按相同范围与摘要引用。数据量大的记录用索引定位，不复制整个运行树。[C01][C02][C03][C04][C05][C08]

正文与证据引用通过当前 commit_gate；摘要清单覆盖定稿、回执及新附件，不给清单自身做循环引用。发回绝对路径、主稿和清单 SHA-256、回执末行、P1–P6 判定和影响签收的未核项。门禁拒绝时按 v4 保留首次输出并报告。最终报告交付后停止，等待统筹复核。[C01][C05][C06][C07]

```claims
C01 | sha | cl579d_cl286_n_launch_ruling_v2/LAUNCH_CL286_N_R2C_v2.md | 41fe63d98c2e69a0938c64252ba253a2c8bb14eac3f296cbdcbc41633cbf7d08
C02 | sha | cl579e_cl286_n_longpath/RULING_CL286_N_LONGPATH_RESUME.md | 2446eae915110c0f6be34ffa48cf65a8f659fffc3ae64e2a25a820a3717b1d62
C03 | sha | cl286_noise_controls_execution/cl579d_launch_records/ACCEPTANCE_PLAN.json | 57f5f6da35d1c06c52bdcd814dfc5006b135cc41eec8a8f9793b6cb4d0be7b0c
C04 | sha | cl286_noise_controls_execution/amendment04_revision09_cl579a_n_r2c/n_resume_records_cl579a/invocation_1795531020223083900_dc4b273bb8a345bd8649fd5b149e126b/NATIVE_RESULT.json | 1625a58baee642d8ba08fd23aaab3001bcd89d92a7f99e9b58a6cf2b21867b2e
C05 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | cl635_skills_release_active/ENVIRONMENT.md | 436ba76f569da16f8abee9f131e26aa4ca2516977e27e06d9ab05dad26da9d5f
C07 | sha | cl637_reviewer_tools_v4/commit_gate.py | 0a15c9ddda3055962f1b7ccd6771c8f0f96061fa189d3b576ec188ebd8c2b0b6
C08 | sha | cl637_reviewer_tools_v4/scan_session.py | 9b46d3408d719d824a60cd29ccaa2697c0f6b32c646394d31f97895c5f8aec03
```
