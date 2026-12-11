# 派发 CL486-b：投影—正负号登记 v0.5 的解决核对（新 Codex 会话）

写于 2026-11-22 13:30（UTC+08:00）。

新开 Codex 会话：不要用写过 `RESOLUTION_CHECK_v0_4.md` 或 `round36_codex\RESPONSE_ROUND36.md` 的会话。

**不使用任何工作流 skill，不使用子代理，不做多代理编排。** 只读；不连接任何服务器；不读取任何真值；不改动任何已有文件。

## 工作目录

`D:\Codex\2026-10-23\task-5\`（下称 T5）

## 先核 SHA-256（不符即停）

- 待核：`cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_5_CANDIDATE.md` — `cedef5600eb819505cf8fe7c2ef7e7a699b9d0f1e7f61c3d81762cd26ecc9fd9`
- 上一版：`cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_4_CANDIDATE.md` — `3d77787173988488404200130110f7fd3db87b5de1fc7329df240e600810b137`
- 上一轮核对：`cl486_projection_sign_v0_4\resolution_codex\RESOLUTION_CHECK_v0_4.md` — `fb434151b64a6b077c3ff9f3b5bb08a01ef685be2f7f2a3543f747566b30def0`
- 第 36 轮两份回答：
  - `cl486_projection_sign_v0_4\round36_codex\RESPONSE_ROUND36.md` — `4a9ab4472793472c4bef1716d787cb25bf4a247304fce87ef7cf6ed618bc83c7`
  - `cl486_projection_sign_v0_4\round36_fable52\RESPONSE_ROUND36.md` — `f3570107a321c55e671bb0ab4dff672d38fbec5196cf9fd45739c50ded33b521`
- 审查方取舍：`cl486_projection_sign_v0_4\READING_ROUND36.md` — `cd2bf33b52fb7ff5fe4757c9c6d4b7f2e49446c8dee9a9973c034be14d5a7bd0`
- 裁定：`cl486_projection_sign_v0_4\RULINGS_2026-11-22_1308_donor_and_womd_seeds.md` — `2a5d88fd9e0f552401548356d79096ee588635b685824730dffb4ebe01321696`

参照代码与规格：`cl474_projection_sign_deletion_minade6\code\cl474_core.py`、`code\cl474_run.py`、`RESULTS_CL474.json`、`cl240_placebo_truth_and_round2\code\cl240_core.py`、`cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md`、`cl436_womd_reader_implementation\code\womdr\`、`cl117_port_entry\rev11\tests\real_chain\unitraj\datasets\base_dataset.py`。

## 要做的事

1. **上一轮必改 1–8 与两条建议：** 逐条判断 v0.5 是否解决（已解决 / 部分 / 未解决），并给出节号与理由。
2. **第 36 轮取舍是否如实落入 v0.5：** 按 `READING_ROUND36.md` 的"采纳""不采纳"逐条对照。
3. **S1 种子规则：** 是否与 `SPEC_WOMD_READER_v0_3.md` 第 59、169 行及 `womdr/readings.py:105-112` 一致；是否留有让两份实现得出不同结果的空隙。
4. **机器核对（必须用脚本）：**
   - v0.5 中每个 SHA-256；
   - 每个 `文件:行号`，打印原文；
   - 第 0 节两组开发集区间：L 用整数规则；J_donor 用 `RESPONSE_ROUND36.md`（Codex）Q5 的精确界公式，并确认三位小数向外取整且包含精确界；
   - 第 3.2 节的 A 式、TV = max_s |Δ_s|、J_own = L_supported + Z_own,loss，逐式验算；
   - 第 1 节第 2 条坐标系的依据（`base_dataset.py` 的变换段、规格第 52 行）。
5. **新问题：** 只报会改变数字或可写结论的问题，每条标"科学"或"工程"。措辞偏好不报。

## 交付

`T5\cl486_projection_sign_v0_4\resolution_codex_v0_5\RESOLUTION_CHECK_v0_5.md`，包含：
- 解决表；
- 脚本与完整输出（脚本另存同目录）；
- 新问题清单（必改 / 建议，附修改文字）；
- 一句结论：可冻结 / 改后可冻结 / 不可冻结。

遇到路径、文件或逻辑不确定，写入交付文件并停下，不要猜。核对报不一致时，不得修改核对使之通过；如改了脚本，写明改了什么、实际比较了哪些项。
