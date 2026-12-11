# 把关记录：CL814 GPT 一侧对正对照 r3 的复审（REVISE）——逐条处置，出 r4

级别 1 - 写错的代价是正对照带着与自身矛盾的句子或缺一步的审计分支进入读数；恢复途径是判据不变，r4 在任何训练窗口打分之前写成，签字前可再改。
Action: none
写于 2026-11-30 23:43，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：复审 [C01]，r3 [C02]，CL813 把关记录 [C03]，冻结设计 [C04]，D5 合成演练记录 [C05]。送审前封存判断摘要前 12 位 `55ba9d9c1375`（cl814s）。

## 1 核对

- 复审摘要 3c9490a9… 与负责人给的一致；第一行 REVISE；所引 r3 与把关记录的行号都对得上（已核）[N01]。
- 第 2 项反例：真实 (+3, −1) mm 时，Y 块的 −d 均值为 −1，原向 d 均值为 +1；漏掉取负得 (+3, +1)，e 的点值为 2，可以通过。成立（已核，代数）[N01]。D5 实现确实对 Y 块取负，合成演练里原向差 7 的 Y 日记为 −7 [C05]。
- 第 4 项"δ 可以小"：两块效应同为 τ 时 δ = m，|m| ≥ τ 推出 |δ| ≥ τ，τ 小时 δ 也小。我在 r3 写的"δ 会大"不准，成立（已核，代数）[C06][N01]。
- 第 3 项：r3 第 32 行"这样的来源就是暴露本身"与第 20 行"单对路径差异分不开"矛盾，成立（已核）[C11][C09][N01]。

## 2 逐条处置（我送审前 / 复审 / 现在 / 理由）

| 项 | 我送审前 | 复审 | 现在 | 理由 |
|---|---|---|---|---|
| 1 论文句子 | 1a 会被接受（0.6） | 接受 1a；第 9 行仍过强，给出收窄的句子 [C08] | **采纳** | 一对拟合不能排除路径偶然对齐；r4 第 1 节改用它的句子，限定"这一对拟合""共同训练窗口""名义 D5 带" [N01] |
| 2a Y 未取负在异号时能通过 | 未想到 | 反例 (+3, −1) | **采纳为措辞与证据** | 点值条件只在真实两块同为正时挡住单块错误；Y 取负的正确性由合成演练的检查支撑 [C05]，r4 第 2 节写明 [N01] |
| 2b 同日配对错位"无害" | 我在 CL813 把关记录写"无害" | 打分前把预测配错目标会改变 J | **采纳，更正措辞** | 我说的"无害"只指两臂已算好的值在窗口间错配；预测与目标的配对是另一项性质，r4 写进打分派发的绑定 [N01] |
| 3 第 32 行矛盾 | 未查到 | 与第 20 行矛盾 [C11][C09] | **采纳** | r4 改为"删表本身，或单对路径偶然对齐，后者分不开"，并保留不设伪块的理由 [N01] |
| 4a 共同有效日 | 未想到 | 合格计数不等于共同有效日；某块不足 5 日即无带 | **采纳** | r4 第 3 节写明在打分时确认，第 5 节失败行加入这一情形 [N01] |
| 4b 第 39 行的预测 | 未想到 | 缺日间方差，撑不住 [C12] | **采纳（删去）** | 不影响判据；改为不作推断、概率已封存 [N01] |
| 摘要：第 28 行路由 [C10] | 我预计"审计无缺陷"分支会被问及（PARTLY） | 映射无误就直接记"无缺陷"跳过了配对与台账审计 | **采纳** | r4 要求块映射、配对、台账三项都审完，才走"审计无缺陷"分支；δ 的判断改为准确的不等式 [N01] |

没有一项是与实验无关的钻牛角尖；第 4b 项分量最轻（只删一句推断），其余都会改变失败时的操作或论文句子 [N01]。

## 3 我的错与对封存判断的比较

- 封存判断里我给 CONFIRMED 0.5、各项全 RESOLVED 0.7；结果是 REVISE、四项全 PARTLY [N01]。
- 第 3 项的矛盾是我在 r3 改了第 2 节，却没有通读第 3 节；第 2a 项是我把"真实点值同为正"当成了默认前提。两处都是改稿后没逐句重读全文。以后每次改设计页，先把改动涉及的论断在全文里搜一遍，再逐句重读 [N01]。

## 4 结论

判据不变。r4 [C07] 只改措辞与失败分支；所改内容都直接回应本轮复审，我认为不需要第三轮，交负责人签字。若负责人仍要复审，复审范围只限 r4 对 r3 的差异。

```claims
C01 | sha | T5\cl814_cl417_pc_r3_confirm_gpt\CONFIRM_CL814_CODEX.md | 3c9490a9a3eb30aac768d3cec7c6f5b49bac0eec3c22a5079cd077ffc844117b
C02 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 1d561d4be94fc426cb8bcd4f305c959508f58efec1e19cff094b835a11390345
C03 | sha | T5\cl813_cl417_pc_criterion_review_gpt\GATE_CL813_REVIEW.md | 7b39e651d071014217a4dc5d604ade0c5e2c2b1419c05f218588a6541cc4b9a6
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | output | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\records\d5_oracle_first.txt | regex "tables": \[\{"x1": 8\.0\}, \{"y1": -7\.0\}, \{\}\] | exactly 1
C06 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "δ = m + (τ_X − τ_Y)/2"
C07 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r4.md | 8d4fdf307b7790bda609a9bca780019cf71d7ece97fccfec94506333e6a5e49d
C08 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 9 | contains "已证明能测出训练集内删表效应的管线"
C09 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 20 | contains "不能把它和删表效应分开"
C10 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 28 | contains "映射无误则按第 5 节"
C11 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 32 | contains "这样的来源就是暴露本身"
C12 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 39 | contains "记忆效应若有几毫米以上"
N01 | nocode | disposition of review comments, algebra on registered definitions and reasoning; no statement about what code does beyond the tagged claims
```
