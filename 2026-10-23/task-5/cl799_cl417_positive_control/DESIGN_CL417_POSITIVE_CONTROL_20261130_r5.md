# DESIGN（修订稿 r5，替代 r4）：CL417 暴露对的正对照——两臂在被删车日的训练窗口上的 e(J)

级别 3 - 写错的代价是给冻结设计 v1.0 加一条放行前提，判据或构造有误时，可能让一个能用的管线被挡住，也可能让一个有缺陷的管线放行进入两臂各一次的 dev 解锁；恢复途径是本页在任何训练标签打分之前写成（训练窗口台账已在建），经 GPT 一侧终审与负责人签字后才执行，执行只用训练标签，可整轮重做。
Action: none
写于 2026-11-30 23:49，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，模板 [C01]。本页替代同目录 r4 [C28]，按负责人 23:48 的意见只改三处措辞：第 3 行的写成时点、第 5 节通过行的论文句子、第 6 节第一条与第 1 节一致。r4 替代 r3 [C25]：按 GPT 一侧复审 [C26] 再改措辞与失败分支，判据不变：第 1 节论文句子收窄到这一对拟合；第 2 节写明点值条件只在真实点值同为正时挡住单块错误，并补预测与目标的配对；第 3 节去掉与第 2 节矛盾的一句、补审计须做全三项；第 4、5 节补共同有效日不足 5 的无带情形。处置见 `T5\cl814_cl417_pc_r3_confirm_gpt\GATE_CL814_CONFIRM.md` [N01]。r3 相对 r2 按 CL813 终审 [C20] 改了解读与失败分支；r2 相对 r1 加了负责人 12:12 裁定的两块点值条件。依据：冻结设计 v1.0 [C02]；dev 评估设计页第 3 节的提议 [C03]；负责人 2026-11-30 11:47 与 12:00 的裁定 [C04][C05]；CL770 的训练窗口覆盖计数 [C06]，已经我重算 [C07]。本页不批准任何运行。我对各区间的概率在写本页之前另行封存，摘要只记在台账与给负责人的回复里，不进任何问询材料。

## 1 论文句子

在被删车日自己的训练窗口上，每臂见过哪一块是已知的：X 块 M_Y 见过、M_X 没见过，Y 块反之。通过时可写的是：对这一对拟合，在每块的共同训练窗口上，保留该块的一臂平均原生 Top-1 ADE 低于删去该块的一臂；两块等权对比的名义 D5 带高于 0。它说明 dev 要用的那套配对、等块平均与带的算术，在真实台账上测出了这一对拟合的训练集内删表差异；它不能排除训练路径偶然与块对齐（第 2 节）[N01]。这个效应包括记住具体样本，也包括从该块车辆与日期学到的分布；本对照不区分两者，两者都属于删表的后果 [N01]。

- 干净结果能支持的最强句子：上面那句，附 e(J)、e_X(J)、e_Y(J) 的点值与 e(J) 的带 [N01]。
- 不能写的：在 dev 上能分辨多大的效应。训练集内删表效应的大小与 dev 上关心的效应量不同，dev 的精度由 T3 的 Δ 规定 [C08]。训练窗口带的半宽 w_train 与 Δ 并列印出，只作描述。

## 2 对立解释与区分它们的观察

- **日难度：** 同窗配对，在块内消去 [C09]。
- **两模型的统一差 m：** 由块间反向等权消去 [C09]，δ 另报。
- **模型 × 块交互：** 设计第 135 行的分解里，原向交互 h_X、h_Y 会进入 e [C22]。两臂同种子、只差删表，交互有两个来源 [N01]：
  - 删表本身改变了每个拟合学到的路况组合，使它在自己保留的块上更好。这是本对照要测的东西的一部分，不是对立解释 [N01]。
  - 单对拟合的训练路径差异（删表不同使批次序列与步数不同）偶然与块对齐。本设计只有一对拟合，不能把它和删表效应分开；D5 带只覆盖日间波动，不覆盖重训波动 [C23]。所以论文句子限定为"这一对拟合"，并另报逐个去掉车辆编号、逐个去掉日期的点值（与设计第 143 行同法 [C24]，只描述，不设判据），看结果是否集中在少数编号或日期上 [N01]。
- **块映射或配对写反：** 真实两块点值同为正时，单块写反、Y 块未取负、两臂互换都会让至少一个块的点值变负，被点值条件挡住（终审第 2 项的推导）[C20]。真实点值异号时不成立：例如真实 (+3, −1) mm，漏掉 Y 块取负会得到 (+3, +1) 而通过（复审第 2 项）[C26]。Y 块取负由 D5 实现完成，并已在合成真值演练里被检查：原向差 7 的 Y 块日在日表里记为 −7 [C27]。预测与目标的配对是另一项性质：每个打分的预测与目标须按窗口号绑定到同一训练 H5 组，写进正对照的打分派发 [N01]。但负值本身不能证明管线出错：真实的统一差 m 也能造成（见第 3 节）。所以不过时先审计，审计结论决定下一步（第 5 节）[N01]。

## 3 对照

- **正对照（本页新增）。**
  - 构造：两臂在 X 块 19 个、Y 块 20 个被删训练车日的合格 ego 窗口上 [C06]，用与 dev 相同的配对、权重与 D5 构造算 e_X、e_Y、e、δ [C10]。只计两臂都有效的窗口。被两臂都删掉的车日已在计数中排除（X 的 06.28 两日、Y 的 06.14 一日），这些日子两臂都没见过。
  - 符号：正 e 表示删去该块编号与日期的拟合误差更高 [C11]，与 dev 的方向约定相同。
  - 判读只看 J（负责人裁定 [C04]）。通过要同时满足两条：训练窗口上 e(J) 的 D5 带下端严格大于 0，端点等于 0 不算（负责人裁定 [C05]）；e_X(J) 与 e_Y(J) 两个点值都严格大于 0（负责人 12:12 裁定）。第二条的理由：一块映射写反时，另一块可以把平均值撑过 0。设计对 dev 的 e_X、e_Y 允许异号 [C18]；这条只用于训练窗口的正对照，不改 dev 的读法。代价（终审第 4 项）：按设计第 135 行，两块效应同为 τ 时点值为 τ + m 与 τ − m，统一差 |m| ≥ τ 时即使效应真实也有一块 ≤ 0 [C22]。此时 δ = m（两块效应相等时），|δ| ≥ τ；但 τ 本身小时 δ 也可以小，不能单凭 δ 判断。审计须完成块映射、配对与台账三项，全部无缺陷才按第 5 节"审计无缺陷"处理，不判为管线错误 [N01]。H、Hdel 用同一套 `metrics.py` 计算，只印点值与带，不作判读。
  - c 与 c − δ 在训练窗口上记 NA。设计里的 c 取"其余 14 个车日" [C12]，是 dev 特有的日集；训练窗口上要定义它，得另选一批两臂都见过的训练日，这是一个新的自由选择，而且不改变 J 的判读。
  - 支持族：新增"正对照族"，即两臂在上述训练窗口上的共同有效窗。车日表按 `vehicle_day` 的 UTF-8 字节序排列，每条带各自新建 PCG64(20261120) 流，按 X、Y 的次序对非空块各调用一次，与 Q7 的约定相同 [C13]。每个非零系数块至少 5 个有效日的规则照用 [C14]。19 日与 20 日是合格计数；实际的共同有效日在打分时确认，任一块不足 5 日即无带，按第 5 节失败行处理 [N01]。
- **负对照：** 沿用已登记的 dev 安慰剂 [C15]，本页不改。训练窗口上不设负对照。
  - 我的理由：正对照在这里只承担"灵敏度前提"一个角色。会让它误通过的偏差要随块身份同向排列；同种子、只差删表的两臂之间，这样的来源是删表本身，或单对拟合的训练路径偶然对齐（第 2 节）。后者一对拟合分不开，论文句子已限定为"这一对拟合"；任意划的伪块也不会重现 X/Y 的交互，所以伪块 e 帮不上忙 [N01]。
  - 被否的方案：在两臂都见过的训练日上划两个伪块，算一个期望为 0 的伪块 e。它要多建一批台账，还要新定一条选日规则，而它能排除的偏差方向上面已经论证过。主要风险是 GPT 一侧终审认为这条论证不够；那时再把伪块 e 加回来，代价约一批台账的卡时。

## 4 分辨率

- 单位是车日：X 19 日、Y 20 日（dev 是 16 日与 10 日）。
- SE(e) = √(s²_X/n_X + s²_Y/n_Y)/2 [C16]。两块日间标准差都为 s 时，SE ≈ 0.16 s（推断）。
- 带下端能否高于 0 取决于效应大小与未知的日间方差，这里不作推断；我的概率已封存 [N01]。

## 5 结果区间

| 区间 | 论文可写的句子 | 下一步 |
|---|---|---|
| 完整性停止（身份、覆盖、键或行序不符），未产生数值 | 不写 | 执行方修正后重跑，只读训练标签，记录重跑原因 [N01] |
| e(J) 带下端 > 0，且 e_X(J)、e_Y(J) 点值都 > 0 | 第 1 节收窄后的那句（这一对拟合，共同训练窗口，名义 D5 带），附 e(J)、e_X(J)、e_Y(J) 的点值与 e(J) 的带；H、Hdel 只印数字；w_train 与 Δ 并列 [N01] | 放行前提满足，进入放行走查 |
| e(J) 带不可用（某块共同有效日不足 5、SE 退化、退化重抽超限），或带不严格高于 0（含 0、端点为 0，或整体低于 0），或 e_X(J)、e_Y(J) 任一点值 ≤ 0 | 不写 | 不开任何 dev 解锁，先审计块映射、配对与台账。审计找到有记录的缺陷：修正后重跑并披露，判据不变。审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定 [N01] |

没有两个区间对应同一句子。最后一行合并了"无带""带含 0""带整体低于 0""某块点值 ≤ 0"四种情形，它们的句子都是"不写"，下一步都是"不放行、先审计"，再按审计结论分两支 [N01]。

## 6 最强的构造

- 估计量、权重、带、随机流与 dev 完全相同，只换窗口集，所以通过意味着 dev 要用的那套算术在真实规模、真实台账上跑通，并在这一对拟合上测出了预期方向的删表差异 [C11]。
- 打分时的身份绑定（终审第 2 项）：打分输入的两份台账头必须分别对应左、右两臂的检查点，车日表必须等于 CL799 归属核对（P2）的结果；两块与两臂同时互换会让判据照样通过、只把块标签互换，靠这一绑定挡住。写进正对照的打分派发 [C20][N01]。
- 从 B7 带进来的教训：B7 只在合成真值上演练过。这一项第一次用真实标签走通台账、打分和 D5 全链；它不经过 dev 的场景读取路径，那条路径由走查补充 01b 的 A1 → A2 覆盖。

## 7 花费

- 台账（不读标签）：两臂两块共约 318 GPU 分钟、约 111 GB，按历史规模线性外推，是估算 [C06]。估算每臂动作 X 块 3,632,776、Y 块 3,864,532。
- 打分：训练标签，CPU 分钟级（推断）。dev 访问：零。
- 工期：约一天，可与放行走查的重写并行。
- 放行顺序：本项通过之前，不开任何 dev 解锁（负责人裁定 [C04]）。

```claims
C01 | sha | T5\cl632_skills_release_r3\TEMPLATE_DESIGN_OUTCOME_r3.md | d9733d7245fe8cd7ef96aa31d12453f700f7a87501cb6f0ab5163c0f3d6c987c
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | sha | T5\cl768_cl417_eval_prelaunch\DESIGN_CL417_EVAL_20261129.md | 83726c381c297b2f6189c1a978d409536b1774369db5560ff5fe23c9171331e2
C04 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130.md | 38584c6955df4124c34496c9188cddbf73e5a3aa67893cd6762ed478ac0bcaab
C05 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C06 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 29 | contains "3,632,776"
C07 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C08 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 173 | contains "w > Δ = **3.1852250056378315 mm** 即追加同删表的 20261008 一对"
C09 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "日难度在块内消去，统一模型差由块间反向等权消去"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 126 | contains "同一录制内窗口等权，同一车日内有窗的录制等权"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 131 | contains "正 e 表示在两块等权的配对比较中，删去该块编号与日期的拟合，比删去另一块的拟合有更高的 Q：J 表示误差增加"
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 133 | contains "其余 14 个车日上原向 d 的均值"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 139 | contains "各表按 `vehicle_day` 的 UTF-8 字节序升序排列"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 142 | contains "每条带的每个非零系数块至少 5 个有效日"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 167 | contains "安慰剂不给零分布"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 141 | contains "SE²(e) = (s²_X/n_X + s²_Y/n_Y)/4"
C17 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130.md | 6f8b734e92e99093fd098416741e4bd95eca9a7342432d455ab51fa10d105360
C18 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 130 | contains "两块各自的点值及名义 95% 带并列，允许异号"
C19 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md | 832c0e1dfcefd2707e16c80f73e50b4ad7ff87930541cd3c7b9991876ab91727
C20 | sha | T5\cl813_cl417_pc_criterion_review_gpt\REVIEW_CL813_CODEX.md | 168b588f5089e0727efe28f308045f1426b7b2da4fb508ad7fe28b85c8433c2f
C22 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "额外原向交互 h_X、h_Y 会给 e 留下 (h_X − h_Y)/2"
C23 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 144 | contains "不能据此推断重复训练的精度"
C24 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 143 | contains "逐个去掉车辆编号，再逐个去掉日历日期"
C25 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 1d561d4be94fc426cb8bcd4f305c959508f58efec1e19cff094b835a11390345
C26 | sha | T5\cl814_cl417_pc_r3_confirm_gpt\CONFIRM_CL814_CODEX.md | 3c9490a9a3eb30aac768d3cec7c6f5b49bac0eec3c22a5079cd077ffc844117b
C27 | output | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\records\d5_oracle_first.txt | regex "tables": \[\{"x1": 8\.0\}, \{"y1": -7\.0\}, \{\}\] | exactly 1
C28 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r4.md | 8d4fdf307b7790bda609a9bca780019cf71d7ece97fccfec94506333e6a5e49d
N01 | nocode | design interpretation, rival explanations and outcome branches; they state nothing about what any code does
```
