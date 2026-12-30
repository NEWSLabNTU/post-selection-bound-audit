# 判断件：学生的恢复标准，九成放在哪一个造数世界上才说得通

Tier 1 - 世界与学生没写死就定九成，用到学生的几行多半会被一条线整批判死；恢复途径：执行方还没有跑这一项，现在能改 [N01].
Action: none
写于 2026-12-28 11:09，主线总表（二）（Claude 对话）。对象：Codex 的学生恢复审阅 [C01] 与科研（11）的候选 [C02]。全是造的数，不含任何实测 [N01]。

## 结论

1. **九成可以用，成对的开关也收。但要把世界和学生一起写死。** 同一个学生、同一条九成线，换一换“替换只是先验换个说法”的造法，恢复比从 28% 到 100% [C03][C04]。只定九成，等于没有定 [N01]。
2. 我建议的整套见下一节，写得进登记，不改已签的两件 [N01]。

## 建议登记的四句

1. **判过不过的世界，用最简单的那一个。** 一个先验特征只取两个值，当开关；开与关一一配对，别的先验相同；底不动；开时 S 与目标走同一段路，长度都一样，关时都不动；不加噪声；窗数与真实格相当 [N01]。
2. **学生与真实格用同一份设置。** 随机特征 1,200 个；带宽与岭系数在训练折里留出一折来挑，不在拟合用过的窗上挑 [N01]。
3. **线：** 甲大于零，且 戊 ≥ 0.9 × 甲，三颗先平均再比 [C02][N01]。
4. **难一点的两个世界只报数，不判过不过：** 开关改成连续特征；每窗的步长改随别的先验变。恢复比与丁行、F − V 并排写出 [N01]。

- 作用：第 1 句查学生是不是真的装好了、用上了先验；第 4 句告诉读者，这个学生学不会哪一类先验 [N01]。
- 会改什么：丁、乙、戊、辛四行与 F − V、ρ 读不读，由它定 [C05][N01]。
- 花费：造数，一个核几分钟到半小时，是我的估计；不占卡、不读真值 [N01]。
- 不做会丢：线一判不过，上面几行全不读 [C05]；判过了也没人知道它漏多少 [N01]。

## 凭什么

**同一个学生，九成线的命运由世界定** [N01]。成对开关、不加噪声，1,200 个随机特征加原始输入，每样 6 批：

| 开关 | 步长都一样 | 步长随别的先验变 |
|---|---|---|
| 取两个值 | 100% [C04] | 45% [C06] |
| 连续特征，在零处切开 | 48% [C07] | 28% [C08] |

- 最简单的那一格，不加原始输入、只用 1,200 个随机特征，也有 97% [C09]。所以已签的学生形式过得了，不用改 [N01]。
- **它拦得住坏学生。** 执行方计划里写的 24 个随机特征 [C10]，最简单的那一格也只有 43% [C11]。24 个是给 50 个场景的小例子用的，别带到真实格去 [N01]。
- **挑法也要写死。** 执行方草稿在拟合用过的窗上挑带宽与岭系数 [C12]。1,200 个特征时，这样挑恢复 57% [C13]，留一折挑是 66% [C14]。已签的原话是“按训练折内的平方误差选”，两种读法都说得通 [N01]。

**难世界里的漏，会直接变成丁行判正。** 加上噪声，三种造法各 20 批，1,200 个随机特征加原始输入，没有半点本窗信息：恢复 63%、59%、71%，丁行却有 16、16、12 批判正 [C15][C16][C17]。先扣掉学生自己会漏的那一份再看，剩 0、1、1 批 [C15][C16][C17]。所以恢复比要与丁行并排写，丁行为正不能说成“先验之外” [N01]。

## 我改了主意的地方

- 打开 Codex 那份之前，我的判断是：九成太高，改成“过一半就算过” [N01]。**这个想法不对。** 单一开关、加噪声的那个世界里，一个什么都没学、只报常数的学生就能恢复 36% [C18]；24 个特征的也有 50% [C19]。“过一半”拦不住它们 [N01]。
- Codex 的成对构造正好补上：只报常数的学生恢复是零。他的证明我重推过，对，前提是没有噪声、底不动 [N01]。他没有试的是：待验收的那个学生在这条线上过不过得去；他自己写明了没有跑 [C20]。

## 现在到了哪一步

- 签字有负责人原话两句 [C21]。Codex 派单把没有供窗那一笔写成 E[(1−I)(W−V)]，别的几层都只算有供窗的窗 [C22]。我的附页只写“加一笔”，没说别的几层算哪些窗，是我没写清；照派单办 [N01]。
- 四格共用程序已经跑过一轮小例子，16 条链都过；回读的程序写错一个单位，改后 1,512 个数都对上 [C23]。**这一轮是同轴的小例子，一般二维的求解还没有验** [C24]。真实格用的就是二维，所以下一步先验它 [N01]。

SUPERSEDED-OK student_bar_check.py 现行件 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\student_threshold_1228_01\STUDENT_RECOVERY_REVIEW_20261228.md | a662dc8d0d24bde79b89448f61153ab4cdfc650224a6bc98c5c1084118325b3d
C02 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | 10 | contains "平均折外 MAE 降幅恢复比不低于90%"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 6 | contains "dense 1200 28%"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 1 | contains "dense 1200 100%"
C05 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 60 | contains "凡是用到学生的行都不读"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 3 | contains "dense 1200 45%"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 4 | contains "dense 1200 48%"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 6 | contains "dense 1200 28%"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_inputs.txt | 1 | contains "cosines alone 1200 97.3%"
C10 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | 10 | contains "独立标准正态频率24列"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 1 | contains "cos 24 43%"
C12 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 150 | contains "loss=np.mean((y-H@w)**2)"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_pick.txt | 1 | contains "recovers 57% of the gain"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_pick.txt | 2 | contains "held-out training fold: 66%"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_charge.txt | 1 | contains "pooled recovery 63%, lower end over batches 58%; swap still wins in 16; after charging the miss measured in the other batches, in 0"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_charge.txt | 2 | contains "pooled recovery 59%, lower end over batches 54%; swap still wins in 16; after charging the miss measured in the other batches, in 1"
C17 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_charge.txt | 3 | contains "pooled recovery 71%, lower end over batches 67%; swap still wins in 12; after charging the miss measured in the other batches, in 1"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 7 | contains "one constant recovers 36% of the gain"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\student_width.txt | 1 | contains "recovers 50% of the gain"
C20 | line | T5\cl_mainline_private_20261226\student_threshold_1228_01\STUDENT_RECOVERY_REVIEW_20261228.md | 16 | contains "没有跑待验收学生"
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_r16_decisions_28.json | bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d
C22 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | 9 | contains "性质 35 两条路径都先把其余项乘有供窗指示 I"
C23 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 19 | contains "独立重核 1512 项符合预期"
C24 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 24 | contains "未验证一般二维求解或原域适配"
N01 | nocode | 本件的判断、建议、手推与读法；造数由本轮程序产生
```
