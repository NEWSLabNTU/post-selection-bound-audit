# 冻结暴露设计 v1.0 修订 01（草稿）：方向只写 e、e 旁报车号刀切标准误、第二对增加触发条件、第二对可在空闲卡上提前训练

级别 3 - 写错的代价是在一次性的 dev 读数上用错读法或错的追加规则，且读后不能改；恢复途径是负责人签字前任何一条都可改，签字后、读任何 dev 标签前仍可另出修订。
Action: none
写于 2026-12-01 14:41，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。被修订文件：冻结设计 v1.0 [C01]。依据：训练正对照把关 [C02]、两份问询及其审查 [C03]、Fable 对负责人问题的回答 [C04]、负责人 2026-12-01 14:37 的意见 [N01]。本页在负责人按确切字节签字、并经 GPT 一侧终审后生效；生效前不读任何 dev 标签。

## 0 为什么改

- 训练窗口正对照判为 FAIL：e(J) = 3.447 mm，带 [0.238, 6.451]；e_X(J) = 14.372，e_Y(J) = −7.478；三项审计无缺陷 [C02]。
- 按设计第 135 行的分解，e_X、e_Y 和 δ 都含整体差 m，只有 e 消去它 [C05]。正对照上 e_Y 的带严格排除 0，方向却与预期相反，而这只说明两臂之间有差，不说明删表效应为负 [N01]。按现行 T2，dev 上任何带排除 0 的对比都可写方向 [C06]，包括块别对比。
- 一对拟合的名义带只覆盖日间波动。训练窗口上按车号刀切法的标准误约 2.09 mm，日自助法隐含的约 1.52 mm（推断）[C02][N01]。
- 现行 T3 只按宽度追加第二对 [C07]。首对 w ≤ Δ 且带排除 0 时，方向会由一对拟合写出，没有任何重复 [C08]。

## 1 改动（负责人 14:37 的意见）

**M1 方向只写 e。** 修改 T2 [C06] 与终局表 [C08]：dev 上只对等块 e 描述方向，规则照终局表原样（w ≤ Δ 且 L > 0 或 U < 0；端点为 0 算带内）。e_X、e_Y、δ、c、c − δ 只报点值与名义带，不写方向，也不作任何块别结论 [N01]。设计第 130 行允许 e_X、e_Y 异号这一条不变 [C09]。其中 δ、c、c − δ 三项是审查方的补充，见第 2 节 S0。

**M2 e 旁报车号刀切标准误（描述，不进任何决定）。** 对每一份报 e 的支持（首对；触发后的第二对和合并），用已登记的逐个去掉车号的点值 [C10]，按 SE_jack = √((n − 1)/n · Σ_i (e_(i) − ē)²) 计算，其中 e_(i) 是去掉第 i 个车号后的 e 点值，ē 是它们的平均，n 是该支持里出现的车号数。它与名义带并列，标为描述；不改变 D5 带、方向规则或 T3 [N01]。

**M3 第二对增加一个触发条件。** 修改第 54 行"只有 T3 可触发" [C11]、T3 [C07] 与触发表 [C17]：首对有效、带可算时，满足下列任一条即追加 20261008 一对：
- w > Δ（原条件不变）；
- w ≤ Δ，且首对 e 的带严格排除 0（L > 0 或 U < 0，端点为 0 算带内）。

判定仍由同一个封存的触发脚本对未舍入值作出，触发记录仍不输出 e、L、U [C12]。由于记录保留 w 与 Δ 的比较，"w ≤ Δ 且已追加"会透露首对的带排除了 0（不透露符号）；这一点照记、披露 [N01]。任一条件触发后，首对结果都标暂定，终局按原表"第二对可用……"各行与原合并规则 [C13]。

**M4 第二对可在空闲卡上提前训练。** 修改第 54 行 [C11]：触发前可以训练第二对，条件是：
- 执行方事先只读核实 241 有一张未被占用的卡，且没有已排队的主线任务（Wayformer、MTR、CL286 等）[N01]；
- 训练配方与首对相同，只换种子 20261008，删表与首对相同 [C11][N01]；
- 只用第一次完成的运行，检查点摘要封存，不重跑、不挑选 [N01]。

未触发时，第二对不在任何 dev 窗口上打分，报告为"已训练、未使用"。触发前第二对不在训练窗口上重做正对照，也不读它在任何窗口上的误差 [N01]。

## 2 审查方补充（待负责人确认，非已裁定内容）

- **S0 M1 的范围。** 负责人的原话只提到块别 e_X、e_Y。我建议把 δ、c、c − δ 一并列入"只报不写方向"：δ = m + (τ_X − τ_Y)/2 [C05]，c 是其余 14 日上的臂间差 [C14]，它们的方向都不是删表效应的结论 [N01]。
- **S1 重复不可用时。** M3 第二个条件触发后，若第二对不可用（原表"已触发追加，但第二对因任何原因不可用"一行 [C16]），首对 e 写"方向未定（重复不可用）"，不写方向 [N01]。理由：M3 的目的是让方向不只靠一对拟合。
- **S2 合并后的方向。** 合并后写方向，除了合并带按原规则排除 0，还要求两对各自的 e 点值同号 [N01]。理由：第二个触发条件是按首对"显著"选出来的，合并估计会偏向首对。

## 3 不改的

Δ、D5 的估计与带、T2 的禁止用语、合并办法（第 200 行）[C13]、F3 与其余 dev 前提，都不改。第 200 行已写明，两对共用 dev 日，追加后带未必收窄 [C13]。

## 4 实现

T3 判定的现有实现只按宽度追加 [C15]。签字后，M2、M3 的实现改动走放行走查：先在合成输入上演练四类情形（w > Δ；w ≤ Δ 带排除 0；w ≤ Δ 带含 0；无带），各给预期分支，再冻结实现摘要。实现改动不在本页范围 [N01]。

## 5 风险

- M3 让"首对显著"多一次重复，代价是一对训练（单臂约 38.5–52 小时 [C02]）。它只会让写出方向更难，不会让写出方向更容易 [N01]。
- M4 若占用了后来主线要用的卡，按"已训练、未使用"处理即可，不影响 dev 读法 [N01]。

签字：＿＿＿＿（负责人，按本文件确切字节；并附 GPT 一侧终审的回执摘要）

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C03 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C04 | sha | T5\cl839_cl417_owner_question_fable\fable\RESPONSE_CL839.md | 57e697e8da6395531d305fdb3a0da09100b28000ed01bc819caf03e47cccba06
C05 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "δ = m + (τ_X − τ_Y)/2"
C06 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 171 | contains "仅在带严格排除 0 时描述方向"
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 173 | contains "w > Δ = **3.1852250056378315 mm** 即追加同删表的 20261008 一对"
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 195 | contains "终局才检查 **w ≤ Δ 且（L > 0 或 U < 0）**"
C09 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 130 | contains "允许异号"
C10 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | 19 | contains "def omit_one(tables, roster, identity_fields):"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 54 | contains "只有 T3 可触发 20261008 一对"
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 177 | contains "不输出 e、L 或 U"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 200 | contains "带未必收窄"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 133 | contains "其余 14 个车日上原向 d 的均值"
C15 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 122 | contains "if width > DELTA_MM else"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 196 | contains "已触发追加，但第二对因任何原因不可用"
C17 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 188 | contains "即使首对带全在零的一侧也只按宽度决定"
N01 | nocode | owner's stated opinions, reviewer's proposed amendment wording and reasoning; not statements about code behaviour
```
