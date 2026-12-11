# 把关记录：CL813 GPT 一侧对正对照修订稿 r2 的终审（REVISE）——逐条处置

级别 1 - 写错的代价是正对照按不准的解读或缺分支的失败处置进入读数；恢复途径是判据不变，r3 在任何训练窗口打分之前写成，负责人签字前可再改。
Action: none
写于 2026-11-30 23:31，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：审阅 [C01]，送审派发 [C02]，r2 [C03]，冻结设计 [C04]，D5 实现 [C05]，`metrics.py` [C06]。送审前的封存判断在 cl813s 目录（摘要前 12 位 `25143dd2ac12`），本记录的第一列取自它。

## 1 核对

- 审阅摘要 168b588f… 与负责人给的一致；第一行 REVISE；全文 4 项，所引 r2 行号与 r2 内容对得上（已核）[N01]。
- 第 2 项的符号推导，我按设计第 135 行的分解 [C07] 重算：正确值记 (x, y)；整体换块得 (−y, −x)，单换 X 得 (−x, y)，Y 未取负得 (x, −y)，两臂互换得 (−x, −y)，换块加换臂得 (y, x)。与审阅一致（已核）[N01]。
- 第 2 项对代码的描述：`metrics.py` 校验窗口与动作键及覆盖 [C08]；`d5.py` 按窗口号配对、核录制与车日，并按车日表的块取负 [C09]。与审阅一致（已核）。
- 第 4 项"τ ± m"：按设计第 135 行，e_X = m + τ_X，e_Y = −m + τ_Y [C07]；τ_X = τ_Y = τ 时点值为 τ + m 与 τ − m，|m| ≥ τ 时必有一块 ≤ 0（已核，代数）[N01]。

## 2 逐条处置（我送审前的判断 / 审阅意见 / 我现在的判断 / 理由）

| 项 | 我送审前 | 审阅 | 现在 | 理由 |
|---|---|---|---|---|
| 1a 解读 | 能让两块同为正的系统来源就是暴露 | 通过只说明每个拟合在自己保留的块上误差更低；删表改变学到的路况组合也能造成 | **改写解读，不认它为对立解释** | 删表让拟合学到不同的路况组合，正是删表的后果，属于本对照要测的东西；r2 把它说成"记忆效应"太窄。r3 改为"训练集内删表效应"，包括记住样本与学到分布，不区分两者 [N01] |
| 1b 单对路径差异 | 分岔不随块同向排列 | 同种子仍有不同批次序列与步数，偶然与块对齐 | **采纳为限定** | 一对拟合确实分不开；设计第 144 行已写带不覆盖重训波动 [C10]。论文句子限定为"这一对拟合"；不加训练 [N01] |
| 1c 逐个去掉编号、日期 | 未提 | 看是否集中在少数编号或日期 | **采纳，只描述** | 同一批打分数据上用设计第 143 行的同法 [C11] 计算，不新增台账，不设判据 [N01] |
| 1d 两臂都没见过的可比窗口 | 未提 | 若效应在其上持续，支持"泛化"解释 | **不采纳** | 两臂都删掉的训练车日只有 3 天（X 两天、Y 一天）[C12]，低于每块 5 个有效日的带下限 [C13]，还要新建台账；而按 1a，它要区分的两种机制都属删表后果，不改变放行判断 [N01] |
| 1e 独立拟合的多对 | 未提 | 跨对反转提示路径差异 | **不采纳** | 要新训练；第二对只由 T3 触发 [C14] [N01] |
| 2 管线错误 | 单块写反、Y 未取负、互换被点值挡；同日配对错位无害；放错块靠 P2 | 同我，另指出换块加换臂 (y, x) 能通过 | **采纳** | (y, x) 下 e 不变，只把块标签互换，对判据无害、对报告有害；在正对照打分派发里绑定"左右台账头对应两臂检查点、车日表等于 P2 结果" [N01] |
| 3 c 与负对照 | c 记 NA，不设负对照 | 同意 | 不变 | 无分歧 |
| 4a 判据松紧 | 不提高 | 保留两条件 | 不变 | 无分歧 |
| 4b τ ± m | 未想到 | 统一差 |m| ≥ τ 时真实效应也会让一块 ≤ 0 | **采纳为解读与分支** | 代数成立；判据不改（负责人 12:12 裁定），但这种失败不判为管线错误：δ 会大，先审计映射，映射无误则记为"审计无缺陷"，dev 解锁暂停等裁定 [N01] |
| 4c 无带 | 未写 | 带不可用也应挡住解锁 | **采纳** | r2 第 5 节失败行没有列"无带"，补上 [N01] |
| 摘要句"单凭负值不足以判定管线出错" | r2 把整体低于 0 直接当管线错误 | 负值不等于管线出错 | **采纳** | 与 4b 同理；失败行改为先审计，有记录的缺陷才修正重跑，否则照记并等裁定 [N01] |

## 3 我漏掉的与对封存判断的比较

- 我在封存判断里给"审阅指出一处判据挡不住的错误"0.30，给 REVISE 0.45，结果是 REVISE。审阅指出的 (y, x) 无害；真正我漏掉的是 4b（τ ± m）、"负值不等于管线错误"和"无带"三处，都在失败分支上 [N01]。
- 原因：写判据时我只问了"哪些错误能骗过判据通过"，没有反过来问"哪些真实情形会让判据不通过"。以后写放行判据，两个方向都要逐一列出 [N01]。

## 4 结论

判据不变。r3 [C15] 按上表改了解读与失败分支，交负责人签字；不需要再送审，改动不涉及判据与构造。

```claims
C01 | sha | T5\cl813_cl417_pc_criterion_review_gpt\REVIEW_CL813_CODEX.md | 168b588f5089e0727efe28f308045f1426b7b2da4fb508ad7fe28b85c8433c2f
C02 | sha | T5\cl813_cl417_pc_criterion_review_gpt\DISPATCH_CL813_CODEX_REVIEW_PC_CRITERION.md | d172ed4de292e8d71a4a7c907a4a56eab56669888675478d571c50572aba416c
C03 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md | 832c0e1dfcefd2707e16c80f73e50b4ad7ff87930541cd3c7b9991876ab91727
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "则 e_X = m + τ_X，e_Y = −m + τ_Y"
C08 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 95 | contains "unmatched window/action coverage"
C09 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 99 | contains "signed[block][day] = float(-mean if block == "
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 144 | contains "不能据此推断重复训练的精度"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 143 | contains "逐个去掉车辆编号，再逐个去掉日历日期"
C12 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\REPORT_CL770_B_AND_C.md | 977df852221160084cca8e11681a8d333837da04ac6c4116d929388470aa5180
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 142 | contains "每条带的每个非零系数块至少 5 个有效日"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 188 | contains "追加 20261008 一对"
C15 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 1d561d4be94fc426cb8bcd4f305c959508f58efec1e19cff094b835a11390345
N01 | nocode | reviewer's disposition of review comments, algebra on registered definitions, and reasoning; no statement about what code does beyond the tagged claims
```
