# CL745 把关：Codex 对 CL743（第 63 次推送整包）的复审——结论“推送照发，更正记入下一份文件”；补充 01 的必须失败情形由补充 02 更正

级别 1 - 写错的代价是第 63 次推送带着一处本该推送前改的错误公开，或下一份更正记录漏掉一条；恢复途径是下一次推送公开更正（推送前的文件字节都在本机）。
Action: none
写于 2026-11-28 21:41，审查方（读交接 CL744 [C01] 后的新审查会话），skills 发布 `T5\cl635_skills_release_active`。本文件随下一次推送公开，与 21:22 更正记录 [C02] 一起，作为负责人定的“下一份文件”的一部分。

服务的论文句子：冻结版允许写的“保住时间延续时，L₁ 一档的植入捕获与第一族一致或不一致”，以及第二族可行性判法事先公开这一点。

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 交接文件摘要与收据 | [C01]，CLAIMS 收据 RESULT: PASS | 相符 |
| 复审文件第一行 | [C03] | PUSH WITH NOTED CORRECTIONS，不是 FIX BEFORE PUSH |
| 推送目录 8 个文件 | 清单 [C04]，本会话在设备上 sha256sum -c | 8/8 OK；未推送（无 verify 克隆） |
| (a) 二次式 x² − 3nx + n − 1 = 0 | 我的推导：κ = 1/2 ⇔ 2R₂ − R₁ = 1，代入 R₂ = (1−x)/(1+x)、R₁ = (1−x)/n 即得；脚本 [C05][C06] | 较小根与 [C07] 的六个值四位相同；n = 10、14、20、30、100、1000 上第一个不可行的整数 e 都等于 ⌈n·根⌉（4、5、7、10、34、334） |
| (b) “第一族里替身不同的成对多数是两个都在场的对象”[C08] | 我的推导：第一族在替身不同的条件下两个替身都在场的概率 = (m² − m)/(n² − m)；脚本 [C06] | Codex 对：n = 14 时 m/n = 0.79 为 0.595，m/n = 0.64 为 0.385，m = 1 为 0；“多数”只在重合约七成半以上成立，界线附近约一半 |
| (c) 期望式 E[S₂,r] = 19 Σ m²/u | 补充 01 [C09]；Codex [C10] | 与更正记录推论一致 |
| (c) “换回 05 原构造必须失败” | 补充 01 第 18 行 [C11]；执行方第二次本地运行 [C12] | 不成立：Codex 的反例（相邻集合相同时两构造都恰为期望）对；执行方夹具候选角色 z = −3.91，没越过 4 |
| 推导 v1.2 第 57 行 | [C13]；脚本 [C06] 的例子 | Codex 对：第一分句“C₂ 比 C₁ 更接近 C_real”等价于 κ > 0，不是 κ > 1/2；C₁ = 0、C_real = 1、C₂ = 1/4 时 κ = 1/4 而该分句为真；同一句后半“更像真实表而不是更像第一族”是对的；整数判法不受影响 |
| 补充 01 的 C03 只含数值输出 | [C09] 的 claims 块 | 对：证明在更正记录 [C02] 更正一，不在枚举输出里；引用小瑕疵 |

## 2 逐条判断

| 条 | 我的原判断（CL743 派发时，前一会话） | 复审意见 | 我现在的判断 | 理由 / 否掉的做法 |
|---|---|---|---|---|
| (a) | 精确式成立 | 成立，另给二次式与整数界线 | 采纳，记入本文件 | 加了闭式，比枚举更硬，不改任何判法。否掉：为它改推导 v1.2——字节已签，判法本来就用整数式 |
| (b) | 只影响 κ 的解释 | 成立，但“多数”依赖重合 | 采纳 | 已核实；更正记录 [C02] 更正二的那一句（字节不改）应读作“重合约七成半以上时多数是两个都在场的对象，重合越低越少”。方向：更弱的是解释句，判法与读数不动；没有更强的推导能保住“多数” |
| (c) 期望 | 对 | 对；标准误用逐抽次总数 | 采纳 | 执行方的 P17 已经这样估 [C14] |
| (c) 必须失败 | 05 原构造必然失败 | 不成立 | 采纳，补充 02 [C15] 改为第一族作必须失败的情形，且运行前算出期望 z ≥ 8 | 第一族与第二族期望的差有精确式：每对相邻窗口每抽次 |W₁∩W₂|²·(1/|W₁∪W₂| − 1/(|W₁|·|W₂|))，事先可算；否掉：只放大夹具让 05 原构造越线——05 构造没有闭式，事先给不出分离，仍是看了结果再调 |
| 第 57 行 [C13] | 没发现 | 第一分句错 | 采纳，记入本文件 | 正确写法：κ_r > 1/2 等价于 C₂ 离 C_real 比离 C₁ 近。否掉：推送前重冻推导 v1.3——字节已签，判法不变，重签只拖阶段 0，负责人 21:22 已定更正进下一份文件 |

不做：无。五条都在科学或核对口径上，没有工程枝节。

## 3 决定

- 第 63 次推送照发：派发 `PROMPT_CL742_timestamp_push63.md` [C16]，负责人 21:22 已说“推送照发” [C17]；复审没有 FIX BEFORE PUSH 级的问题。
- 下一次推送（带 v1.3 冻结）要公开的更正：21:22 更正记录 [C02] 与本文件；本文件第 1、2 节就是对 (b)、第 57 行、补充 01 必须失败情形与引用小瑕疵的更正。
- 补充 02 [C15] 交负责人发给 CL739 r2 会话。
- 推送回报到了以后我核克隆、写 PUSH63_DONE。

## 4 我的错（本会话之前，写 CL743 的会话）

- 补充 01 的必须失败情形写成普遍成立，没在一般重合下推它；与交接第 5 节记的“保住 X 的构造先在一般扰动下推 X”是同一类，TALLY +1。
- 更正二里“多数”一句没有按重合推。

```claims
C01 | sha | T5\cl744_handoff_planted_signal_after_push63_review\HANDOFF_CL744_PLANTED_SIGNAL_AFTER_PUSH63_REVIEW_r2.md | 40a359911bb50ddec2b591739c473230914b5ca10b90aa28b1003285d656b856
C02 | sha | T5\cl743_rulings_2122_corrections_and_review\RULINGS_2026-11-28_2122_three_items_and_corrections.md | 9fd9bf89ce57fd38a55b5947347f6d27e96f452f1b12c8944f96dc2b16c40982
C03 | sha | T5\cl743_rulings_2122_corrections_and_review\REVIEW_CL743_CODEX.md | cb021f3531c8f7b9911670c4c9897925fad15aeabe65c48f017182ede99af58a
C04 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\SHA256SUMS_push63.txt | 06c054c1d924d34d5c0b39bf2f31ae2f6bf6dd81f51af4bd1ef7a2ad91a6554e
C05 | sha | T5\cl745_gate_cl743_codex_review\check_cl743_review.py | ffdfc0956f5429a2956882806c0b3e70746344c7a5603fdfc839f87165975aaf
C06 | sha | T5\cl745_gate_cl743_codex_review\check_cl743_review_run1.txt | b0dce37618a1ecb42032ac77b0f618cae6edeee8c8e18e627798435507f03116
C07 | sha | T5\cl743_rulings_2122_corrections_and_review\exact_retention_check_run1.txt | cad2c6f0ad91de4667d468818458642a0774cf5aa721cee05b01d61d5d92bb87
C08 | line | T5\cl743_rulings_2122_corrections_and_review\RULINGS_2026-11-28_2122_three_items_and_corrections.md | 31 | contains "第一族里替身不同的成对多数是两个都在场的对象"
C09 | sha | T5\cl743_rulings_2122_corrections_and_review\PROMPT_CL739_r2_SUPPLEMENT_01.md | c11a4306ac4cdf25e1faf3d167f7f0bc2506962a34814293ea3ac268338875bf
C10 | line | T5\cl743_rulings_2122_corrections_and_review\REVIEW_CL743_CODEX.md | 9 | contains "Estimate sampling error from whole-draw totals"
C11 | line | T5\cl743_rulings_2122_corrections_and_review\PROMPT_CL739_r2_SUPPLEMENT_01.md | 18 | contains "实际值应明显低于期望"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\records\local_tests_run2.out | 405 | contains "CHECK P17.cand observed=(0.41, -3.91, True, True)"
C13 | line | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | 57 | contains "κ_r > 1/2 等价于 C_2 比 C_1 更接近 C_real"
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\ACCEPTANCE_PLAN_CL739_SUPP01.md | 10 | contains "逐抽次总数的样本标准差"
C15 | sha | T5\cl745_gate_cl743_codex_review\PROMPT_CL739_r2_SUPPLEMENT_02.md | 84c066a709c2f63161bf826b18241de54e3efe478a0e512342ca5abcde2c31fc
C16 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\PROMPT_CL742_timestamp_push63.md | d4ad71063b039b41c2455dcc2b70ea0dfa8183827e15a70916006132372ec7db
C17 | ruling | T5\cl743_rulings_2122_corrections_and_review\RULINGS_2026-11-28_2122_three_items_and_corrections.md | 9 | contains "冻结版和推送派发核过，推送照发"
```
