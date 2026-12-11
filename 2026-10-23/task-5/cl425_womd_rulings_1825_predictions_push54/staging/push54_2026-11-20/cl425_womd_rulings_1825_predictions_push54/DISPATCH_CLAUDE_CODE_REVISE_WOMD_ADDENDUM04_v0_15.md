# 派发：WOMD 补充说明 04 改到 v0.15（冻结候选稿）

审查方写于 2026-11-20 18:30（UTC+08:00）。发给写出 `REPORT_CL406_WOMD.md` 的那个 Claude Code 会话。不使用 workflow skill、子代理或多代理编排。**在第 54 次推送的回报 `cl425_womd_rulings_1825_predictions_push54\REPORT_CL425_PUSH54.md` 出现之后才动手**（要用里面的提交哈希与时间）；没有就停下说明。

## 这一版是什么

v0.14 已经确认复核（0 MUST），用户 18:25 签收了冻结前的各项选择。v0.15 把这些写进去，更新状态，作为交给用户批准确切字节的冻结候选稿。**不改任何臂、终点、判据、区间水平、数值门槛、读法或英文句。** 发现要动这些才能写通的地方，停下报告，不自行改。

不运行任何研究代码，不连服务器，不打开任何 WOMD 评估真值、预测分片、逐窗或逐场景结果、切分清单、留出或封存数据。只写下面“输出”里的三个文件。先核每个 SHA-256，不符就停。

## 输入（T5 = `D:\Codex\2026-10-23\task-5\`）

- `cl366_draft_womd_addendum04_v0_11\out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md` — `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4`
- `cl415_gate_push53_cl286_rev04_womd_v0_14\CONFIRMATION_WOMD_ADDENDUM04_v0_14.md` — `8ecb29a6ae4ffbfd10aa4863e5d297281732a8d3e0a78c9030675204681ec640`
- `cl425_womd_rulings_1825_predictions_push54\RULINGS_2026-11-20_1825_womd_signoff.md` — SHA 见同目录 `SHA256_CL425.txt`
- `cl425_womd_rulings_1825_predictions_push54\WOMD_PREDICTIONS_v1_0.md` — `b6eab35c5d4b857a65be6e6bc0708a3e1bd357662a614754d5e78efc13bd95fd`
- `cl407_rulings_1306\RULINGS_2026-11-20_1306_two_confirmations.md`
- `cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL306_v0_2.md` — `ae30fa22241124d7ca45517253cb4a0915619d06fb91c0f78e8d13b0937d7f6e`
- `cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL308_v0_2.md` — `0c21f6edbf78059b64a7e0426b07537a1399cc61d28c9209bbe45805b53e9737`
- `cl418_execution_amendments_cl306_cl308\REVIEW_EXECUTION_AMENDMENTS.md` — `bb52f2d5…`（核全值，写进正文）
- `cl414_timestamp_push53\REPORT_CL414.md`（第 53 次推送：提交 `50dc6308b45ba53bb7deb6decf549abe5a61e390`，2026-11-20 16:45:58）
- `cl425_womd_rulings_1825_predictions_push54\REPORT_CL425_PUSH54.md`（第 54 次推送）
- CL308 的两份续跑回报（在 `cl308_womd_noise_controls_presealing\` 下，文件名含 `RESUME2`、`RESUME3`；SHA 前缀 `8670e232`、`079587dd`，核全值）

## 要改的地方（行号指 v0.14）

1. **标题与版本表。** 标题改 v0.15，写明 v0.14 经确认复核（0 MUST）、本版为冻结候选稿、待用户批准确切字节。版本表：v0.12、v0.13 两行的留档改为第 53 次推送（照 `REPORT_CL414.md`，先核清单里确有这两份）；v0.14 一行的“写于”照 `REPORT_CL406_WOMD.md` 填确切时刻，留档改为第 54 次推送（照 `REPORT_CL425_PUSH54.md`）；加 v0.15 一行。加一段“v0.15 相对 v0.14 的改动”，逐条列本节各项。
2. **确认复核的唯一一处更正。** 照 `CONFIRMATION_WOMD_ADDENDUM04_v0_14.md` 里写的那一处引用更正改，一字不多改。
3. **去掉正文里的“待确认”。** 第 277、373、448、465（两处）、532、579 行，以及第 595、614 行的“冻结时由用户过目”：改为注明裁定出处。出处用 18:25 的裁定记录；其中已由 13:06 裁定确认过的，照 13:06 的记录注明，不重复归到 18:25。版本沿革各“改动说明”段里的历史文字（如第 37、38、50–56、67、87、89 行）不动。
4. **C6。** 第 8 节第 8 条（第 540 行）改为同时绑 `SPEC_CL308_v0_2.md`（`5e17c74b…`，原值不变）与 `AMENDMENT_01_SPEC_CL308_v0_2.md`（`0c21f6ed…`）。凡正文把 CL306 规格 v0.2 作为执行依据引用的地方，同样加绑 `AMENDMENT_01_SPEC_CL306_v0_2.md`（`ae30fa22…`）。两份修订各自写明不改生产一侧的规则；这一句照修订原文引，不改写。
5. **第 9 节状态栏。** 加一栏“状态（2026-11-20，写 v0.15 时）”，只对下列几行填新内容，其余写“无新记录”：
   - CL306 移植规格与“最终评估窗口集的排序规则……的绑定”一行（第 571 行）：执行修订已写、已复审（0 MUST）、已随第 54 次推送留档；排序规则的绑定见修订 A1、A1a（引修订的行号）。
   - “CL306 与 CL308 的执行修订”一行（第 572 行）：同上，给出两份修订、复审的 SHA 与推送。
   - 第 1a 步约定一行（第 579 行）：已随 CL306 修订 A6 写定。实现、接入、替身验证三行不变。
   - 第 9、10 项执行规格一行：照 CL308 两份续跑回报写到回报所载为止（各闸的通过与否、停在哪里），不写回报里没有的。
   - `WOMD_PREDICTIONS` 一行（第 583 行）：v1.0 已定稿（SHA 如上），随第 54 次推送留档。
   - 独立复审一行（第 584 行）：加 v0.14 的确认复核（0 MUST）。
   - P2 一行（第 587 行）：已写，见下一条。
6. **P2 状态句。** 第 288 行那一段，把末尾两句（自“写 v0.11 时，重新冻结、真值阶段的派发……”起，到段末）整个换成下面这段原文，一字不改：

   > 截至 2026-11-20 18:30（审查方据本机文件写）：CL286 照修订规格的重新冻结尚未完成，它的修订 04 仍在 241 上做不读真值的演练（`cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_05.md`，`7dca6c7e2a6b94ca449fbf843555edd2ec284cf1cf813b72c3e4ec5484a28471`）；真值阶段未派发；nuPlan 噪声对照的真值读取为 0 次。正式访问日志（`cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`）的 SHA-256 为 `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3`，与该演练之前所记的值相同。按本机记录，nuPlan 噪声对照没有产生过任何带真值的结果，审查方与用户都没有看到过这样的结果。此状态在用户批准冻结之前若有变化，由审查方在冻结记录里另写。

7. **第 10 节。** 追加一条：用户 11-20 18:25 的裁定（裁定记录的路径与 SHA），列 C1、C2、C3、早先五项、C6 的写法与两条审查方补充。

## 输出（都写在 `cl366_draft_womd_addendum04_v0_11\out\`）

- `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_15.md`
- `CHANGES_v0_14_to_v0_15.md`：逐处列 v0.14 的行号、改前、改后；末尾写一句对 v0.14 与 v0.15 做全文比较后，除所列各处外无差异（给出比较用的命令）。
- `REPORT_CL425_WOMD_v0_15.md`：两份文件的 SHA-256；你没能核实或没法照写的地方；正文里是否还剩“待确认”“未核”字样及各在哪一行。

回复里只给三个文件的 SHA-256 和“没能照写的地方”一节。
