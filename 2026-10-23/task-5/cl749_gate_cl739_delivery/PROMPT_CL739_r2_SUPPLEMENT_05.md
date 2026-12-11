# CL739 r2 补充 05：交付把关后的三件事——派生前的网格完整性检查、可行性记录的机器可读文件、P05.gate 的处理

级别 1 - 写错的代价是 v1.3 在网格不完整时静默取错源行，或派生入口读不到可行性结论；恢复途径是 v1.3 冻结前的最终差异审阅与真实运行前的完整阅读。本补充不批准任何真实读取。
Action: run [v1.3 候选包 C05]
写于 2026-11-28 23:12，审查方（读交接 CL744 [C01] 后的审查会话），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。收件：交付了 `REPORT_CL739.md` [C03] 的 Claude Code 会话。把关记录 [C04]。

发送条件：负责人把本补充发给你，即批准你照做，也表示他确认了第 2 节那份转录。

## 1 派生前的网格完整性检查（性质，不是实现）

- 性质：派生入口在任何派生之前，确认每个可替换窗口的替换表是 o 优先的完整 14 × L_w 网格；不是时停止，不派生、不跑任何组。
- 保护的约束：置换只在窗内换对象（05 第 2 节第 1 项）；`row_off + π·L + ρ` 的取行方式依赖这一点 [C06]。
- 必须失败的情形：合成夹具上删去某窗口一行（或打乱一窗的 o 优先次序），派生入口拒绝并说明原因。
- v1.2 已有可用的检查函数 [C07]；用不用它由你定。改动只在 `run_planted.py`（或其调用链）里，`own` 与两个变体路径的输出仍须与 v1.2 逐字节相同（P03 照跑）。

## 2 可行性记录

- 派生入口的 `--feasibility-record` 与解锁的 `feasibility_record_sha256` 用 `T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md` [C08]（两行：G_direct、P_del 都“不可行”，并绑定负责人签过的签字页与签字记录的摘要）。签字页本身不改。
- 在合成夹具上加一条：用这份文件的格式（含 claims 块等其他行）跑一次解析，两项都判不可行、第二族组全部拒绝；必须失败的情形是某一行重复或缺失时拒绝。

## 3 P05.gate

审查方接受，不改检查、不重跑（理由见把关记录 [C04] 第 2 节第 1 条：并列上的“严格大于”已由 P05.gate_must_fail 检验，真实输入分位数处并列为 0）。冻结记录里照写为已知缺陷。

## 4 不做与次序

- v1.3 冻结记录仍不定稿，等补充 07；07 的协方差排位的实现另有补充，不在本补充里做。
- 交付：改动的文件与 SHA、验收计划的一行补充（运行前记摘要）、本机与 241 的测试输出（第 1、2 节两条加 P03），然后停下。

```claims
C01 | sha | T5\cl744_handoff_planted_signal_after_push63_review\HANDOFF_CL744_PLANTED_SIGNAL_AFTER_PUSH63_REVIEW_r2.md | 40a359911bb50ddec2b591739c473230914b5ca10b90aa28b1003285d656b856
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\REPORT_CL739.md | 5fd725ff41d765a387f91ffc3b614e0670d1bf2e012d02d92fca0e795a80d1aa
C04 | sha | T5\cl749_gate_cl739_delivery\GATE_CL739_DELIVERY.md | 2cb2388ff2be78e7867bdb11f27803495d6dfe31493be1eba52fe4bf449bcc74
C05 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate.tar | dcddc9057d8774b2228d85cd6b0108579991939bfcbb1bfdc5808c932eb47d73
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\planted.py | 318 | contains "src_row, src_o = perms.index_arrays(dev)"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\core.py | 767 | contains "def variant_binding_check(dev, lab, variant):"
C08 | sha | T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
```
