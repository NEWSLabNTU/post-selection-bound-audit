# EVIDENCE_ADDENDUM07_DELTA_20261129：补充说明 07 各条“核对 / 记录”所需的证据（只列新增的行）

级别 3 - 写错的代价是冻结 07 之后某条要核的事拿不到证据；恢复途径是冻结前补齐，本表不批准任何运行。
Action: none
写于 2026-11-29 09:45，审查方，skills 发布 `T5\cl635_skills_release_active`。底表是 05 的证据清单 [C01] 与 06 的增量 [C02]；本表只列 07 草稿 v0.15 [C03] 新增的行。

| 需要它的条文 | 证据 | 写出者 | 只在何时存在 | 由谁、何时比对 | 状态 |
|---|---|---|---|---|---|
| 07 第 3 节第 1–8 项的定义 | 已知答案的合成例子 P24 (a)–(e)、第 6、7 项一例；演练三张合成表的方向 | v1.3 r3 测试与演练 [C04] | 一直在 | 审查方已核（把关记录 [C05]）；GPT 一侧最终审阅 | 已有 |
| 07 第 3 节第 3 项独立随机流 | 种子表新流 `[739, 11, m, w]` 在冻结记录 r3；P23 | 执行方 | 一直在 | 冻结记录 | 已有 |
| 07 第 3 节第 7 项分界值 | 同一读数文件里任意两窗版的等尺度值；与覆盖文件差小于 1e-12 | 运行自身 | 运行后一直在 | 读数时 | 演练已核 |
| 07 第 5 节第 6 项“阶段 3 结束前不读” | 源码不引用（P22）；执行方工具记录里首次打开或取回新文件的时间晚于阶段 3 结束；atime 在 relatime 下不单独作证 | 执行方 | 工具记录一直在 | 审查方把关真实运行交付时 | 真实运行时产生；运行派发要写明这一项 |
| 07 第 3 节第 9 项“未算出”的处置 | 新文件的 `status` 与失败记录 | 运行自身 | 运行后一直在 | 读数时 | 演练 P26 已核 |
| 07 第 5 节第 7 项的四支 | 读数文件里对应策略的 U 位置；新文件里的 k̄_F 与状态；L* | 运行与读数 | 读数后一直在 | 写论文句子时 | 真实运行时产生 |
| 已有输出不变 | r2 与 r3 在同一合成表上的逐字节比较 | 执行方 | 一直在 | 冻结记录 | 已有 |

- 结论：没有只在某一时刻存在、运行不保留的证据；没有“拿不到”的行。

```claims
C01 | sha | T5\cl736_planted_signal_prelaunch\EVIDENCE_PLANTED_SIGNAL_20261128.md | 0e13e1f012300decdfb829db4ba32033f4309aa092b73b7e51b2d2a0ce81e17b
C02 | sha | T5\cl740_family2_construction_amendment\EVIDENCE_ADDENDUM06_DELTA_20261128.md | 5a23622698431ccbd5b37ce58ddfcd3bc2a675643b7c9245c67f67e178c2f4b9
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_15.md | b35d9ee7decf14fa56dac929271632339d8ba18f392a5de42fa4b94db9b74438
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\REHEARSAL_SUMMARY_CL739_SUPP07.md | 7b9432e6fdb3c742d32f549755ea89dc0132add96d979f4322d16b23fec1650d
C05 | sha | T5\cl763_gate_supp07_delivery\GATE_CL739_SUPP07_DELIVERY.md | 6c9fb23488139de9a4d848d65672c087cb62d1dff72c0a0f09744cd61f9ded4a
```
