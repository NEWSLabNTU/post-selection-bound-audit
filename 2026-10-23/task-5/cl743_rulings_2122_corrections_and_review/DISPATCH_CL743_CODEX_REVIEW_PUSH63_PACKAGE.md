# CL743 派发：推送前复审第 63 次推送的整包（补充说明 06 冻结版、推导 v1.2、模拟、21:11 裁定记录、README、推送派发）与 21:22 的更正（给 Codex）

级别 1 - 写错的代价是带着一处没人发现的错误把文件公开并作为“事先写定”的证据；恢复途径是推送前改，或在下一次推送公开更正。本派发不批准任何运行。
Action: read-only
写于 2026-11-28 21:27，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL741_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：你新建的 `T5\cl743_rulings_2122_corrections_and_review\REVIEW_CL743_CODEX.md`；别的文件一律不动。可能的花费：你的会话额度。

发送条件：负责人把本派发发给你，即批准你照做。

## 1 背景

第 63 次推送还没发。推送目录 [C03] 的清单列 8 个文件。负责人 21:22 指出 21:11 裁定记录 [C04] 里审查方的一个公式错了（精确保持率是交并比 (n − e)/(n + e)，界线极限 1/3，不是 ln2/2）；他定：该记录不重冻，更正写进下一份文件。审查方复核时另发现推导 v1.2 [C05] 第 3 节假设 (a) 有一句说过头。两处更正都在 [C06]，精确枚举在 [C07][C08]。负责人要求阶段 0 加报相邻窗口的重合分布，补充见 [C09]。

## 2 你要做的事

1. 第 0 步：核本派发旁的回执，核 [C02]–[C09] 的摘要；推送目录里按清单 [C03] 逐行重算；任何一项不符就停下。
2. 通读推送目录的 8 个文件与推送派发 [C10]，找错：数学错、与 05 冻结版 [C11] 或彼此矛盾的句子、把建议写成裁定、引用对不上原文。已知的两处（[C06] 列的）不必重报，只判 [C06] 的更正本身对不对。
3. 对下面三点各答：成立，或不成立并给出反例。
   - (a) 精确式：相邻两窗口都在场的对象，第二族下替身相同的概率等于该角色两窗口对象集合的交并比；有限 n 时 κ 降到 1/2 的 e/n（[C08] 的数）。
   - (b) [C06] 更正二：第二族里替身不同的成对总有一个替身只在一个窗口里，因而 c_diff 两族相同是一个可能偏的假设；它只影响 κ 的解释、不影响判法与读数，这一说法对不对。
   - (c) [C09] 用 S_2,r 的期望核对实现：期望式对不对；“换回 05 原构造必须失败”是否成立。
4. 写 `REVIEW_CL743_CODEX.md`（英文，不超过约 500 词，第一行 `VERDICT: PUSH AS IS`、`VERDICT: PUSH WITH NOTED CORRECTIONS` 或 `VERDICT: FIX BEFORE PUSH`），然后停下。第三种必须指出哪个文件哪一行、错在哪里。不提新议题；不评价 κ 的 1/2 界与负责人已签的条文取舍。

## 3 约束（不可变）

同 CL733 派发 [C12] 第 3 节。读取范围限于本派发引用块里的文件与推送目录。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl740_family2_construction_amendment\CONFIRM_CL741_CODEX.md | 6b5ef6362a12fdf5500d0b1f43f6b5f346e9c2e799cc43e1bbc181363f3aed0f
C03 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\staging\push63_2026-11-28\SHA256SUMS_push63.txt | 06c054c1d924d34d5c0b39bf2f31ae2f6bf6dd81f51af4bd1ef7a2ad91a6554e
C04 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\RULINGS_2026-11-28_2111_four_items.md | 165a448d8952c8dd628c614dd92864d519f72d744a8531f367934c0ce1c9de01
C05 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C06 | sha | T5\cl743_rulings_2122_corrections_and_review\RULINGS_2026-11-28_2122_three_items_and_corrections.md | 9fd9bf89ce57fd38a55b5947347f6d27e96f452f1b12c8944f96dc2b16c40982
C07 | sha | T5\cl743_rulings_2122_corrections_and_review\exact_retention_check.py | b3b59d1cff10ac8f9a5f96489ab524783957445cd87d81dc7e4bb0fbd57b4f43
C08 | sha | T5\cl743_rulings_2122_corrections_and_review\exact_retention_check_run1.txt | cad2c6f0ad91de4667d468818458642a0774cf5aa721cee05b01d61d5d92bb87
C09 | sha | T5\cl743_rulings_2122_corrections_and_review\PROMPT_CL739_r2_SUPPLEMENT_01.md | c11a4306ac4cdf25e1faf3d167f7f0bc2506962a34814293ea3ac268338875bf
C10 | sha | T5\cl741_rulings_2111_freeze_addendum06_push63\PROMPT_CL742_timestamp_push63.md | d4ad71063b039b41c2455dcc2b70ea0dfa8183827e15a70916006132372ec7db
C11 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C12 | sha | T5\cl733_planted_signal_design_codex_final_check\DISPATCH_CL733_CODEX_FINAL_CHECK_PLANTED_SIGNAL_DESIGN.md | b6c2267684df686777cfa2d571d4d656162137a8c5ac5e62b22fcb7d2f4f6216
```
