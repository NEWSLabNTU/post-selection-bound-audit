# CL290 第 1 部分报告：本窗口的换对象前向在"N6 + 预存偏移库"之上的增量

执行方 Claude Code，2026-11-18。依据：设计 `DESIGN_CL290_v0_1.md`（`f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`）第 2–5 节；规格 `SPEC_CL290_PART1_v0_1.md`（`5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6`）；补充 `SUPPLEMENT_01_CL290_PART1.md`（`048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd`）；派发 `PROMPT_CL290_PART1_DISPATCH.md`（`ef31c8624d4bdcea3a76846536ca8a7bf2222a26d9ae100b38c5600411b604c2`）。代码冻结记录 `part1/CODE_FREEZE_CL290_PART1.md`。

范围：AutoBot、nuPlan 开发集（2,915 个窗口，2,455 个可替换）、三个系统（种子 20261006 / 20261007 / 20261008）。收益为 Top-1 ADE 的减少量（mm），三级零扩展、日等权。开发集事后分析，不作确认性结论。主判定只用三系统平均；各种子的状态只作描述。本报告只给定义、数字与按设计原文机械归入的读法。

记号：C-med 为修正基线（P10 中位数修正）；N6 为 CL259 的 N6(F0)；S、S_donor 为 CL259 的 S(F0)、S_donor(F0)；T1 = N6 原样 + 库阶段 R(D_K)；T2 = T1 + 本窗阶段 R(O)；T1[K] 为 K 固定的 T1；M1、M2 为设计第 2 节的两个描述臂。"− C-med"指对修正基线的配对增量。
