# 派发 CL486：投影—正负号登记 v0.4 的解决核对（新 Codex 会话）

写于 2026-11-22 12:38（UTC+08:00）。

**不使用任何工作流 skill，不使用子代理，不做多代理编排。** 只读；不连接任何服务器；不读取任何真值；不改动任何已有文件。

## 工作目录

`D:\Codex\2026-10-23\task-5\`（下称 T5）

## 要读的文件

1. 待核：`T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md`
2. 上一版：`T5\cl485_projection_sign_v0_3\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_3_CANDIDATE.md`
3. 两份审阅：`T5\cl485_projection_sign_v0_3\review_codex\REVIEW_PREFREEZE_v0_3.md`、`T5\cl485_projection_sign_v0_3\review_fable52\REVIEW_PREFREEZE_v0_3.md`
4. 审查方的分类：`T5\cl485_projection_sign_v0_3\READING_PREFREEZE_v0_3.md`
5. 裁定：`T5\cl486_projection_sign_v0_4\RULINGS_2026-11-22_1231_projection_sign_prefreeze.md`
6. 参照代码与结果：`T5\cl474_projection_sign_deletion_minade6\code\cl474_core.py`、`code\cl474_run.py`、`code\report.py`、`RESULTS_CL474.json`；`cl240_core.py`（自行定位，按 SHA 确认）；WOMD 读取器 `womdr\item12.py`、`womdr\seed_main.py`（路径见 `T5\cl483_projection_sign_registration\SURVEY_CL483_BINDING.md` 与 CL436 的 `SURVEY_PROJECTION_SIGN_MODULE.md`）。

## 要做的事

1. **逐条解决表。** 对两份审阅的每一条必改与建议，列：原文要点 → v0.4 的对应位置（节号）→ 判断（已解决 / 部分解决 / 未解决 / 按记录不采纳）→ 理由。"不采纳"的两条以 READING 第四节为准，只判断理由是否成立。
2. **机器核对（必须用脚本，不凭眼看）：**
   - v0.4 中出现的每个 SHA-256，对实际文件重算；
   - v0.4 中引用的每个 `文件:行号`，打印该行内容，判断是否指向所述代码；
   - 开发集 L 的三颗区间：从 `RESULTS_CL474.json` 的 `seeds.<s>.metrics.min6.delete.sign.1.all` 读 N、hit、majority，按 v0.4 §8.4 的整数规则算两个候选，确认区间外取整且包含两者；
   - §0 的恒等式证明与 §3.2 的 A 式、§2 的 p = q + (1 − q)·L 换算，逐式验算（可用随机数值检验）。
3. **新引入的问题。** v0.4 相对 v0.3 新写的内容（Youden 判据、bootstrap 规格、计数自检、句 A–E、§8.5 失败处理）是否自相矛盾、是否存在两位独立实现者会得出不同数字的歧义。只报真正会改变数字或改变可写结论的问题；措辞偏好不报。
4. **分类。** 每条发现标"科学"（改变判据或可写结论）或"工程"（只影响实现一致性）。

## 交付

`T5\cl486_projection_sign_v0_4\resolution_codex\RESOLUTION_CHECK_v0_4.md`，包含：解决表、机器核对的脚本与输出、新问题清单（必改 / 建议，各附理由与修改建议文字）、结论一句（可冻结 / 改后可冻结 / 不可冻结）。脚本另存同目录。

遇到路径、文件或逻辑不确定，停下来写入交付文件并报告，不要猜。
