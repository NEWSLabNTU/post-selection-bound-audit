# 裁定草稿（待签）：CL417 训练正对照 FAIL——按审计无缺陷支处理，标明让步，进入放行走查

级别 1 - 写错的代价是在正对照判据未满足时放行 dev 评估，或把让步写成通过；恢复途径是放行走查与 dev 解锁仍各自把关，dev 尚未打开。
Action: none
写于 2026-12-01 12:10，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。本页是草稿，负责人按确切字节签字后生效；问询（CL834）回来后若需改动，另出新版。依据：签字设计 r5 [C01]、冻结设计 v1.0 [C02]、把关记录 [C03]、我的重算 [C04]、负责人 2026-12-01 12:05 的意见 [N01]。

## 1 决定

1. CL826 训练正对照记为 **FAIL**：e(J) 带下端 0.238 > 0，e_X(J) = 14.372 > 0，但 e_Y(J) = −7.478 ≤ 0 [C05]。
2. r5 第 5 节失败行要求的三项审计（块映射、配对、台账）均无缺陷 [C03]，按该行"审计无缺陷"支处理 [C06]。
3. 原因归入 r5 第 3 节事先写明的代价情形：统一差 |m| ≥ 删表效应 τ 时，即使效应真实也有一块点值 ≤ 0 [C07]。这一归因是推断：τ_X、τ_Y 没有被测量 [N01]。
4. 不测 m。进入放行走查；dev 解锁仍由放行走查逐项把关，本裁定不开任何 dev 解锁 [N01]。
5. 这是对正对照判据的**让步**，在把关记录和论文中标明 [N01]。另一处偏离：r5 第 5 节失败行的论文句子为"不写" [C06]，本裁定改为允许写下面第 3 节那一句，附全部披露 [N01]。

## 2 依据

- 读数（已核，审查方独立重算逐位相同）：e(J) 3.447 mm [0.238, 6.451]；e_X(J) 14.372 [8.424, 19.596]；e_Y(J) −7.478 [−10.809, −4.623]；δ 10.925 [7.710, 13.952] [C04][C05]。
- 方向：X 块 19 日中 16 日、Y 块 20 日中 18 日 M_X 更差；逐个去掉任一车号或日期，e(J) 在 1.56 到 4.47 mm，e_Y(J) 在 −8.07 到 −6.69 mm [C03][C08]。
- 审计：块映射由 CL799 归属脚本按样本键逐窗对照两份冻结训练清单（X 块窗不在 M_X 清单、在 M_Y 清单，Y 块相反，带改标反例）[C09]；配对由同句柄逐位历史核对与逐窗交接摘要 [C03]；台账由检查点与台账头绑定及动作数 [C03]。
- 负责人不采用测 m 的三条理由 [N01]：
  - X、Y 车号的全部训练车日都被某一臂删除 [C10]，两臂都见过的车日只能来自别的车；
  - 正确的检验是对 τ_Y = e_Y + c、τ_X = e_X − c 求 D5 带，不能把 e_Y 当作常数，按 τ ≈ 3.4 mm 估计，带多半仍含 0；
  - 花费应按 CL799 台账实际约 13.8 小时计 [C11]。
- 冻结设计允许 dev 上 e_X、e_Y 异号，dev 读数 e 在构造上消去 m [C02][N01]。

## 3 披露文字

论文（英文，方法或附录，原样使用）：

> On the deleted vehicle-days' own training windows, the block-balanced contrast e(J) between the two arms was 3.45 mm (nominal D5 band 0.24 to 6.45 mm), in the direction of higher error for the arm that did not train on the block. The pre-registered positive-control criterion also required both per-block contrasts to be positive, and it was not met: e_X(J) = 14.37 mm and e_Y(J) = −7.48 mm. The two arms differed by a model-wide margin (δ = 10.93 mm, band 7.71 to 13.95 mm); under the design's additive decomposition, a model-wide difference larger than the exposure effect makes one per-block contrast negative even when the effect is real, a case named in the registration. Block membership, window pairing and ledgers were audited directly and found consistent. We report the positive control as not met and proceed to the development evaluation as a disclosed deviation. The result concerns this single pair of fits; the band covers day-to-day variation, not retraining variation.

把关记录（中文）：正对照判据未满足（e_Y(J) ≤ 0）；按 r5 第 5 节审计无缺陷支，经负责人裁定进入放行走查，标为让步；归因为推断，分块效应未测量 [N01]。

## 4 不做的事

- 不测 m，不补任何训练窗口台账或评分 [N01]。
- 不写分块效应（"删去某块，该块误差升高约 X mm"），不把 τ_X、τ_Y 的推断值写进论文 [N01]。
- 不改 r5、冻结设计的任何判据、Δ 或 T3 规则；不改 dev 上 e_X、e_Y 的读法 [N01]。
- 不用 H、Hdel 替代 J 作判定；不重算、不重跑 CL826 [N01]。
- 本裁定不批准任何 dev 解锁 [N01]。

签字：＿＿＿＿（负责人，按本文件确切字节）

```claims
C01 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C04 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C05 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\READOUT.json | c6de4fbc8c73c6690286fbbc13a36b0b92374ad57399e62cf8c52239b1b3b545
C06 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 47 | contains "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"
C07 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 28 | contains "时即使效应真实也有一块 ≤ 0"
C08 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C09 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 49 | contains "expected = {block: False, other: True}"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 111 | contains "X 的全部 21 个训练车日"
C11 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md | 15 | contains "于台北时间 2026-11-30 16:18:13 启动，于 2026-12-01 06:06:40 退出"
N01 | nocode | owner's stated reasons and the decision, disclosure and exclusions of this draft ruling; not statements about code behaviour
```
