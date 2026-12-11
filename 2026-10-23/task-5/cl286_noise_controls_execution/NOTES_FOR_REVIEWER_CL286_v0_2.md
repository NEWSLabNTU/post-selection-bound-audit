# CL286 v0.2｜请审查方核对的两处来源

原 Q1–Q7 的裁定已写入规格 §9。以下两处影响执行时能否取得指定参照。（`REVIEW_BY_REVIEWER_CL286_v0_1_REV2.md:13–21,39`）

1. **R 闸所需的正式 S0 是否保留了 60 帧？** 补充说明要求同种子、同窗、六个模态全部 60 帧 xy。`run_window` 先接收完整预测，`store=full` 保留整段，`xy30` 写盘只保留前 30 帧 xy。三份正式头的 SHA 已知，当前材料未给出三颗种子的实际存储模式及独立完整 S0 的绑定。执行方先只读核头和正式交付索引。若某颗仅有 `xy30` 且找不到对应的完整正式 S0，该颗停在 R，记录缺失的来源，保留 60 帧判据。〔补充 §1〕（`NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:19`，`ledger.py:77–103,137–142`，`SPEC_CL286_v0_2.md:19–20,74`）

2. **U32 的“B6 表”是否指 CL155 的候选数表？** 补充说明点名 CL182 的 B6 表。CL182 报告在两份 `T2_A2_candidate_count.csv` 和三种子汇总中列出了精确的行键 `common support (L_w >= 32): H^(n)`，层为 `n=32`、指标为 Top-1 ADE、统计量为 day-equal mean。报告的 B6 节另列 ego 与非 ego 记录。请确认上述 CL155 行与补充指定交付物的对应关系。执行方逐种子核原表、SHA、窗口支撑与抽样定义；来源不能对上时保留待核，不重算 U32，也不换量。〔补充 §4〕（`NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:34–36`，`REPORT_CL182.md:378,404,904,930,1432,1458,1834–1852`，`SPEC_CL286_v0_2.md:40,164`）
