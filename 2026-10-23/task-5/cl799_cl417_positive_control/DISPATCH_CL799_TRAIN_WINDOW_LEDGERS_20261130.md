# CL799 派发：正对照的训练窗口清单、训练 cache 与两臂台账（不打分、不读误差）

级别 2 - 写错的代价是数小时卡时与约百 GB 盘，或建出的窗口不是两臂各自见过／没见过的那批样本、让正对照测错对象；恢复途径是全部产物不读标签、可整轮重建，正式件与 dev 资产不动。
Action: launch
写于 2026-11-30 12:15，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，按路径与摘要附上，从其 `---` 行到文末的规则全部适用。依据：负责人 2026-11-30 12:12 的裁定（训练窗口台账现在就开建，不等终审）；正对照修订稿 r2 [C02]。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md` [C03] 的执行会话。这项与补充 02b 互不依赖，先后由你安排。

**输入（第 0 步由你的脚本逐件核摘要，不符即停）：**
- 资格判据：r4 计数脚本 [C04]（其中的 `valid_window` 与按录制、锚点去重），以及它的 243 回执 #3242 [C05]；
- 两臂身份与数值约定：A2/A3 落位检查器 [C06]；
- 两臂训练样本清单：A4 序列核对脚本 [C07]（第 23、26 行绑定两臂冻结清单，M_X 为 db89a81c…、M_Y 为 27d145bb…）[C08][C09]；
- 工具：CL131 工具包，包摘要 914a27ae…，与 dev 台账相同；其中 cache 构建 [C10]、台账 [C11]。

**写入：** 241 与 243 上本任务的新根；PC 上 `T5\cl799_cl417_positive_control\cl799_build_01\`。

**下游：** 修订稿签字后，用这两份台账在训练标签上打分，按 D5 读 e(J)。

**可能的花费：** 约 318 GPU 分钟、约 111 GB，这是 CL770 C 按历史规模线性外推的估算 [C12]。

## 0 这项工作支持论文的哪句话

在被删车日的训练窗口上，同一套配对、等块构造能测出"没见过的一臂误差更高"（正对照）。这一步只把要比较的输入和两臂的预测准备好，不算任何误差。

## 1 科学约束（触到任何一条就停下报告）

1. **不打分。** 不计算任何误差、J、H、Hdel。不读训练 H5 的 `center_gt_trajs` 数值；资格判定只读未来掩码，与 CL770 C 的做法相同 [C04]。不碰任何 dev、确认、封存或留出资产。判据在修订稿签字前不能被数值影响，所以这一步保持盲态。
2. **窗口清单。** 按 r4 的资格判据完整枚举，不用 r4 里为计数而跳过同一录制其余窗口的复用捷径。排除两臂都删掉的车日。每块的车日数、录制数、窗口数，由你的脚本从回执 #3242 读出后比对，必须相等；数字不得手抄。
3. **见过与没见过要用两臂的冻结训练清单核实，不能只凭车号推断。** X 块每个窗口的训练样本都在 M_Y 的清单里、都不在 M_X 的清单里；Y 块反之。
4. **两臂共用同一份训练 cache。** 用 CL131 `cache_build`，`--split train`。每个窗口的 T1 必须逐位通过 [C13]：由重算行重建的 S0 等于训练 H5 记录，这就是"模型训练时看到的那个样本"。候选数 L_w = max(N_w − 14, 0)。
5. **两份台账。** 用 CL131 `ledger`，两臂检查点与 A2 相同 [C06]。数值约定与 dev 台账一致：批大小 128、highest、确定性、CUBLAS `:4096:8`（设计第 252 行 [C14]）。在训练台账上按 A3 的同一套自检，即同输入重复前向、置换、批次翻转，容差照设计第 252 行 [C14]。
6. **正式件与 dev 资产一字节不动。** 开始前和结束后都用 A0 的同一脚本复核基线（A0/B6 的做法）。所有写入只在本任务新根。
7. 工程问题（环境、路径适配、241 与 243 之间的数据搬运、盘位、续跑）由你在上述约束内自行解决，事后记录。
   - 长任务脱离会话运行，可续跑，每步有回执。
   - 盘选不与正在运行的训练争用的位置，并报告选择。
   - GPU1 显存够时可以与其他账户共卡（负责人已确认）；A3 式自检兜住数值。

## 2 要核的性质（我写性质；验收计划由你写，首次运行前记录其摘要）

- **P1 清单与回执相等。** 反例：删去一个窗口，比对必须失败。
- **P2 归属。** 反例：把一个 Y 块窗口放进 X 块，核对必须失败。
- **P3 T1 逐位。** 反例：改动一个 S0 值，核对必须失败。
- **P4 两臂同一份 cache、同一窗口顺序，台账覆盖全部窗口与动作。** 动作集按 L_w 规则构成：N_w > 14 时 14 个删除加替换，否则无删除与替换。反例：少一个动作，核对必须失败。
- **P5 两臂身份、数值约定与自检。** 反例：换成另一臂的检查点摘要，核对必须失败。
- **P6 正式件与 dev 资产前后一致。**
- **P7 盲态。** 范围记录里没有任何对 `center_gt_trajs` 数值、打分或误差的读取。

## 3 交付（交付后停下）

- 报告：开头写结论字段（PASS 或 STOP、每块车日、录制、窗口数、动作数、T1 与自检结果）。
- 窗口清单及其摘要；cache 头；两份台账头；全部检查的原始输出。
- 验收计划及其首次运行前的摘要。
- 前提清单（共享扫描脚本生成）。
- 范围记录：工具调用中的写入与删除。
- 交付文件摘要清单。

## 4 停下的情形，以及要防的失误

- 停下报告：计数与回执不等；归属核对失败；T1 不过；需要读误差或真值数值；需要改 CL131 工具或 r4 判据；任何操作会触碰正式件或别人的数据。
- 不许为了凑够计数而放宽或收紧资格判据。
- 不许静默丢弃窗口或动作。
- 不许改检查直到它通过。
- 看不懂就问，不要猜。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md | 832c0e1dfcefd2707e16c80f73e50b4ad7ff87930541cd3c7b9991876ab91727
C03 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180
C04 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_243_training_count_r4.sh | 497be0df5a29cb9c803705342715f4c33819706a600168bd4ec6d979ff5ad006
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3242_10.4.42.243\stdout.txt | 3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\launch_241_a2_a3_once.sh | e8bc457ddbe63995f8bbcd507014cbb2d3063ce19938b4b7d560f6595452bb8c
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_241_a4_sequence.sh | d93d6d45e35c8743c069aaa8d363d518a785151fdcb7f297563050b96fd1dd8a
C08 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_241_a4_sequence.sh | 23 | contains "db89a81c"
C09 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\read_241_a4_sequence.sh | 26 | contains "27d145bb"
C10 | exec | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C11 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C12 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 29 | contains "3,632,776"
C13 | line | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | 6 | contains "must equal the H5 tensors bit for bit"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains ":4096:8"
```
