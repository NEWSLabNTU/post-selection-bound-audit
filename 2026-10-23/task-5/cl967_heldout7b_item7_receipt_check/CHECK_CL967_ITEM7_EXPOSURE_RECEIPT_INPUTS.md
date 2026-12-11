# 核对记录 CL967：7b 凭据第 7 项（暴露）回执的输入，按负责人 15:17 第 2 条逐项对上

Tier 1 - 写错的代价是 7b 回执绑错暴露工件或计数；恢复途径是按本表所列原件重核。本件不放行任何东西，也不是回执本身。
Action: none
会话「留出线7b」记于 2026-12-05 15:30。负责人要求回执汇编时绑上设计修订 01 与训练正对照 FAIL 的裁定，并把已知城市敏感性、七编号 26 日逐项对上 [C01]。登记的要求原文见 [C02]（第 7 项）与 [C03]（主域的定义）。[N01]

## 1 要绑的工件（已核摘要）

| 工件 | 文件与摘要 |
|---|---|
| 冻结暴露设计 | [C04] |
| 设计修订 01 r5 | [C05] |
| 训练正对照 FAIL 的裁定 r5 | [C06] |
| 负责人对修订 r5 与裁定 r5 的确认（原话抄录与确认记录） | [C07][C08]，确认范围写在记录第 25 行 [C09] |
| 两对终局交付与复核 | [C10][C11] |
| tight/wide 普查与剔窗的交付复核 | [C12] |

## 2 逐项对上（Claude Science 在云端从原件计算）

计算读的是两对终局的全精度汇总 [C10] 与逐车日表 [C13]，两份文件的摘要在计算里重算，与声明块相同。[N02]

| 登记的要求 [C03] | 原件里的值 | 结果 |
|---|---|---|
| 主域 7 个车辆编号 | X 块 5 个（veh-12、16、17、26、38），Y 块 2 个（veh-35、47），合计 7 个不同编号 | 对上 |
| 主域 26 车日 | X 块 16 日加 Y 块 10 日，合计 26 个车日；J、H、Hdel 各四种支持上都相同 | 对上 |
| 23 个登记拉斯维加斯日与 3 个未认证日 | 已知城市敏感性里 Y 块由 10 日减为 7 日，X 块 16 日不变，主域剩 23 日，减去的 3 日都在 Y 块 | 对上 |
| 已知城市敏感性 | J、H、Hdel 三个指标的已知城市一支都在，可用状态为真；汇总另有未认证 Y 日的单列项 | 对上 |
| 第三层记跳过 | 冻结设计第 6 节记“跳过：可选层未启用”（设计原文） | 对上 |

## 3 还没做的

- 回执本身（第 7 项一页：上表各工件的路径、摘要、日期与对上的结果），在 7b 前与其余各项一起汇编。[N01]
- 论文写法负责人已定不在本线 [C01]，回执不写读法。[N01]

```claims
C01 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 4 | contains "第 7 项回执汇编时"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 294 | contains "冻结暴露设计版本与 SHA-256"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 161 | contains "dev 交叉以 7 个车辆编号、26 车日为主域"
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C06 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C07 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\OWNER_DECISION_S3_R5_SOURCE.txt | 492cf5615623fe98a9f24578e8e81f343c3fdc4c12b03fa2e90cee19d8dbde79
C08 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C09 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | 25 | contains "确认范围：S3 纳入"
C10 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
C11 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d
C12 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 7bde8917840e9a9ad26d7f65f6b6e23bbb793f8212ddc1566276f8f5d1580013
C13 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\effective_days.csv | 1c1db1b5b0c58abb07b530842d9852b677bf94257fa0b390dc48fbec6c8ccdce
N01 | nocode | 核对记录的范围与后续；不是对代码行为的断言
N02 | nocode | 计数由 Claude Science 的计算单元从所绑原件读出，计算记录在本会话的云端运行里
```
