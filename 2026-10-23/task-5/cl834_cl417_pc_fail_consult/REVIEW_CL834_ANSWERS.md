# 审查记录：CL834 两份问询回答（Codex、Fable）的逐条判断

级别 1 - 写错的代价是按不对的意见改披露或开 dev；恢复途径是 dev 仍暂停，所有建议待负责人裁定。
Action: none
写于 2026-12-01 12:50，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。输入：Codex 回答 [C01]、Fable 回答 [C02]、发送前审查 r2 [C03]、问询材料 r2 [C04]。

## 1 核对

| 项 | 来源 | 结果 |
|---|---|---|
| Fable 发送的就是材料 r2 | [C03]，发送记录的材料摘要 | 等于 56e18428…（已核） |
| Codex 回执 | [C05] | RESULT: PASS（已核） |
| 共同训练日 97 = 139 − (22 + 23 − 3) | 冻结设计第 17、111–112 行 [C06][C07] | 属实（已核） |
| Codex 对 B 的条件概率 32%（39 日）、50%（97 日） | 我按其公式重算 | 门槛 11.69、10.92 mm，概率 0.32、0.50（已核，推断前提照其所设） |
| Fable：两个 τ 带不可能同时排除 0 | e_X、e_Y 带的下侧距离 5.95、3.33 mm，和 9.28 mm 大于 τ̂_X + τ̂_Y = e_X + e_Y = 6.894 mm [C08] | 属实，与 c 无关（已核） |
| Fable：步数与保留样本数对应 | 100 × ⌈529,498/128⌉ = 413,700，100 × ⌈526,206/128⌉ = 411,100 | 两式都成立（已核，批 128 是推断） |
| Fable：清单 → 启动记录 → 检查点 链未写明 | 归属脚本绑定的两份 run_record 摘要 2d239011…、13ebe8d6… [C09] 等于两臂终态原件里的 run_record；M_X 终态把 step 413,700 的 epoch-100 检查点记为 f152b9e2… [C10]；M_Y 运行谱系把 step 411,100 的检查点记为 c1a4580d… [C11] | 链已由文件闭合（已核） |
| 单臂训练耗时 | M_X 终态 elapsed 187,436 s（约 52 h）[C10]；M_Y 约 38.5 h；两次都记为有共用干扰 | 已核 |
| 按车号聚类的粗略标准误 | 逐个去掉 7 个车号的 e(J) 点值 [C12]，刀切法 | 约 2.09 mm，e/SE ≈ 1.65；日自助法隐含的 SE 约 1.52 mm（推断：Y 只有两车，刀切法很粗） |

## 2 逐条判断

**两家都对、必须采纳：**
- δ 不是整体差 m：δ = m + (τ_X − τ_Y)/2 [C13]。我的披露草稿写"两臂相差一个整体差距（δ = 10.93 mm）"，把推断写成了测量。这是我的错 [N01]。
- 方向句只对平均成立：Y 块上，训练过这些窗的一臂误差反而更高，必须明说 [N01]。
- 稳健性要一起报：H、Hdel 的 e 带都含 0；逐个去掉后 e(J) 最低 1.56 mm；以及登记的对立解释（训练路径偶然与块对齐）[N01]。
- 偏离要说准确：r5 失败行的论文句子是"不写"，登记的下一步是暂停、等负责人裁定；写出 e(J) 一句本身就是偏离 [C14][N01]。
- 正对照未确立灵敏度时，dev 上若得到接近 0 的结果，不能读成"没有暴露效应"（Codex 第 2 节，Fable 第 2 节）[N01]。这是对论文结论最重要的一条。

**有价值，但我不采纳其做法：**
- Fable 提出在共同训练车上划伪块做安慰剂，以量出车号层面的臂差异质性。问题本身是对的：带只覆盖日间波动，不覆盖车号聚类，我的刀切法粗算也指向同一处 [N01]。但它要约 35 小时台账（97 日按线性外推），而且共同车两臂都见过，那里臂差的异质性与 X、Y 块"一见一不见"的处境不同，换算回来还要再加假设。不做；改为在披露里报车号刀切法的标准误 [N01]。
- 方案 B：不做。两家与负责人的理由一致：只测其他车、要额外的可迁移假设；按 Fable 的推导，它在任何结果下都不能让两块同时排除 0 [N01]。

**我反驳的一条：Codex 建议保持 T3 时序、不提前训练第二对。**
- 它的理由是没有量化的排期收益，且要隔离第二对的信息。
- 排期收益现在可以量化：单臂训练 38.5–52 小时 [C10]；T3 触发概率约 0.8（推断）。
- 更重要的是，第二对还有调度之外的用处：在同一批训练窗口上重做正对照，是唯一能检验"训练路径偶然与块对齐"这条登记对立解释的办法（r5 第 2 节 [C15]）。
- Codex 提的隔离条件我全部采纳：配方冻结；只用第一次完成的运行、封存摘要、不重跑；第二对的 dev 打分仍只在 T3 触发时进行 [N01]。

**偏题或价值低：**
- Fable 提出在评分侧找使 M_X 整体变差的不对称，并比训练损失。它自己也承认，这在可加模型下不影响 e，不进入任何决定 [N01]。
- Codex 担心第二对的成败信息影响首对决定：首对的追加决定是脚本按 w 与 Δ 机械执行、封存的，不受影响。这一点用隔离条件覆盖即可 [N01]。

## 3 新出现的风险（推断）

Fable 指出，两对在同一批日上合并，不能缩小日间共同成分的方差。若这部分占大头，追加第二对后半宽仍可能大于 Δ；按冻结设计第 198 行，结论就只能写"未达精度目标" [C16][N01]。再加上训练窗口上的效应本身只有约 3.4 mm，与 Δ 同量级，dev 上的效应更可能小于它。CL417 的 dev 读数有相当可能只给出"精度不足"的结论，这一点应在放行前想清楚 [N01]。

```claims
C01 | sha | T5\cl834_cl417_pc_fail_consult\codex\ANSWER_CL834_CODEX.md | 951bfdbeb05902df864a784b4c0805d8a4e4762f0c81d7a69c8ad52240c5b2ce
C02 | sha | T5\cl834_cl417_pc_fail_consult\fable\RESPONSE_r2.md | 4bcd5bedbb8cb260e206b9d7a5696b6cf4c9202332cf268107a6d16d294bdbea
C03 | sha | T5\cl834_cl417_pc_fail_consult\fable\PRESEND_REVIEW_r2.md | 185eaa8af4eaec3d73a529922b2c64d38b5925dbf7b13a2a39aa7eaacd9f086e
C04 | sha | T5\cl834_cl417_pc_fail_consult\PACKET_CL834_CL417_PC_FAIL_r2.md | 56e184286a96b7da5b716f7fa93eb87a294908e428c44e4f047f0d1c1500826c
C05 | output | T5\cl834_cl417_pc_fail_consult\codex\CLAIMS_ANSWER_CL834_CODEX_2.txt | regex ^RESULT: PASS | exactly 1
C06 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 17 | contains "139"
C07 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 112 | contains "2021.06.28_veh-26、2021.06.28_veh-38"
C08 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C09 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 13 | contains "2d2390111e51a1c156f5025b61071c89cef3748d1fa55e7c54b6b66e8adea9cd"
C10 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\terminal.json | 93ff114e4ec731db44c1f4c8ae07762eb1945202e931aa1c222d23096f85ffd0
C11 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\RUN_LINEAGE.jsonl | c641300e5f3cb133f7aeb1c01a688977ca75e525e8dff95ef66bd1f75b8e2da3
C12 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "δ = m + (τ_X − τ_Y)/2"
C14 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 47 | contains "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"
C15 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 20 | contains "单对拟合的训练路径差异"
C16 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 198 | contains "未达精度目标"
N01 | nocode | reviewer's assessment of consultant arguments, inferences and recommendations; not statements about code behaviour
```
