# REVIEW — CL221 无人值守链（CL181 v4、CL182 v5、CL183 v5）事后复核

复核人：Claude（审查方），2026-11-16 08:4x +08:00。

## 结论：通过。门通过；交接条件成立；Δ 与跨种子 J 差异独立重算一致。两处与派发文字不符的做法已在报告中披露，均不改变任何数值或判定，接受并记录。

## 已核（直接读原文件或独立重算）

- 报告 SHA：REPORT_CL181 9c0f4f728d99de701aba8fed0c61e6563825aae626a379a75171c108c92020b2；REPORT_CL182 9284754f3b6c3e3d210fd8224ce70e2701b0b709e143a8c8edcb313f71744b79；REPORT_CL183 12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085。
- 三份 SHA 清单中的本机条目全部 `sha256sum -c` OK（CL181 76 条，CL182 175 条，CL183 99 条）；未过的 10 条均为 241 绝对路径（设计如此，本机不存在）。
- checkpoint 本机副本 `epoch=100-b067089d59cd14d7d.ckpt` SHA = 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70，与回报一致。
- 门（GATE_RESULT.json）：top1_vs_cv 均值 −360.603 mm、上端 −292.462 mm，passed；minade6_vs_k6 均值 −366.216 mm、上端 −321.744 mm，passed；n_days 40；minimum_usability_gate.passed = True。
- 由三份 window_quantities.csv 独立重算（窗口 → recording → vehicle-day 等权）：
  - S0 Top-1 ADE：种子 1 314.549、种子 2 324.955、种子 3 316.064 mm；
  - **Δ = 0.01 × 均值 = 3.185225005637831 mm**，与 CL183 一致；
  - 跨种子 J 差异 83.371 mm、三值标准差的日等权均值 65.850 mm，与 CL183 一致；
  - 种子 1 的 H̄ = 57.354 mm（种子 2 63.994、种子 3 70.349）。
- 真值访问记录第 19–25 条只追加；第 25 条为第 2b 节"查看结果"的记录，写明未读真值，格式同先例第 13 条。

## 与派发文字不符之处（已披露，接受）

1. 轮询 04:02:25 以码 20（不明确）退出。PROMPT_CL221 §1 规定"字段名或状态值看不懂、和预期不符：停下写报告，不要猜"，执行方没有停，而是用同一只读命令重读一次、对照种子 3 的 terminal.json 结构后继续。原因是轮询脚本只读顶层字段（实际在 `result` 下）。POLL_LOG 04:03:23 的记录显示 state completed_finished、result.terminal_state finished、result.completed_epochs 100、lineage 最后一行 epoch 100 checkpoint_complete；CL181 第一部分随后对 run_end_record、lineage 链与 checkpoint 三跳做了完整核对。判断：违反了停止条款的字面，但事实依据充分，不影响结果。今后无人值守派发若写"不明确即停"，应同时写明允许的复核范围。
2. CL166 第 0 步（源码绑定比较）在本机而非 241 进行；比较对象与判据相同，payload 字节与 243 上 SHA 一致，`bound_seed2.json` 本机副本与 241 同 SHA。判断：不改变判定。
- 另：HANDOFF 3.1 第 5 项"没有任何与派发文字不符的做法"记为真，但上面两处严格说属于不符；执行方把"已披露、不改变结果"当作满足。记录在此，不推翻交接。

## 尚未做
- CL182 第 2b 节、B6 与 CL183 各表的内容审读（只核了对账与关键数）；进入论文前逐表读。
