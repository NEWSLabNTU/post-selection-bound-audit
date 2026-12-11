# 把关记录：旧主审查会话的签字前通读（READTHROUGH_SUPP07_v0_12.md）

级别 3 - 写错的代价是签字冻结的 07 里留着向内取整的数、出处不准的裁定标注或读不出确定做法的定义；恢复途径是 v0.13 与 CL761 差异确认。
Action: none
写于 2026-11-29 01:00，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4。对象：通读 [C01]；07 v0.12 [C02] → v0.13 [C03]；设计页 r7 [C04] → r8 [C05]。

## 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 通读摘要 | 本机重算 [C01] | 一致 |
| 交付者 | 通读写定行 | 写出 `HANDOFF_THIRD_MODEL_LINE_20261127.md` 的旧主审查会话，不是 CL744 的作者；负责人交给它，照收 |
| 通读范围 | 通读第 0 节 | 06、推导 v1.2 与 21:58–22:24 四份裁定本轮没重读（11-28 已读全文，摘要未变）；r7 结果表本轮没重读。对签字前通读可接受 |
| 1 写定时已知信息一条的出处 | 22:40 裁定记录 [C06] | 成立：四句原话有“覆盖界为主读数”“改推导 v1.2 第 6 节”；“不写成局限”在他附的理由里；“第二族不跑”来自停点与 22:56 签字页 |
| 2 95% 向内取整 | 复算输出 [C07] | 成立：候选级 0.9493018621，“只降到”是剩余等效样本的下限说法，向外取整为 94%。同一数还出现在 07 “不能写”与设计页论文句子，通读漏了“不能写”一处，审查方补改。79%（0.7907）与 97%（0.9710）方向对。这是审查方的错（v0.6 起写成 95%） |
| 3 反向时的比较语 | v0.12 第 45 行 [C08]、第 60 行 [C09] | 采纳：比较语按 F 的正档写，反向投影没有可比的阶梯，写“小于最低正档”会被读成与所测阶梯可比。改为只在 k̄_F > 0 时写，反向照报 k̄_F、k_{−F} 与位置；设计页两行对应改，封存概率的事件（|k_F| < 2）不变 |
| 4 第 8 项用哪张表哪一级 | 05 第 29 行 [C10]；07 第 3 节第 1 项 | 采纳：f、f_g 定义在 (w, o, i) 上，派生标签是 Top-1；f_del 在 (w, o) 上；补写与第 1 项同口径 |
| 5 第 1 节次要读数过头 | v0.12 第 16 行 [C11] | 采纳：与第 3 节第 4 项“只作描述”和“不能写”对齐 |
| 6、7 两处记号 | 审查方 CL759 把关 [C12] | 通读同意，照改 |

## 判断

- 七处全部采纳，另补“不能写”里同一个 95%。都不改读数、判法或分支。
- 第 3 点我考虑过保留反向比较语、只加一句“方向相反、阶梯只测了正向”：句子更长，读者仍可能拿它比，不如不写。
- 改动只在 v0.13 写定行沿革、第 0 节一条、第 1 节一句、第 3 节第 8 项一处、第 4 节主句与对齐句与“不能写”、第 5 节第 7 项理由一处；设计页 r8 三处。

```claims
C01 | sha | T5\cl760_supp07_readthrough\READTHROUGH_SUPP07_v0_12.md | 049e99282dbd8ab2049062b3bf1b1826cd149164c512d12823345119894361ea
C02 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | e36a12949b0376d968aaf48ec6e425a9d3909bc438409ca7d308cba07aed54be
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_13.md | 220dbdede628cd11ea9538dcc665290deec3bb5f3a7cf6755ee0f83369e53d39
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r7.md | 1252ec3617b254ac6aa219a787c1757769f06008cfd20771101447c072603c33
C05 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r8.md | 4c46dc4d5ae923d2551f99e2977367f45a20fa4ff739c408f7f5a9412122c5a6
C06 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2240_stage0_stop.md | 21a308aff27ece44aad41173b5c2b94e90357ef4cfd360c21f4b144a2a5a11dd
C07 | line | T5\cl750_neff_recompute\recompute_neff_run1.txt | 3 | contains "0.9493018621392225"
C08 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 45 | contains "比较语按该形式实测的正档"
C09 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 60 | contains "−F 不是所测形式，没有阶梯与 L*"
C10 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 29 | contains "Top-1 的派生标签 = 背景 + a·f"
C11 | line | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_12.md | 16 | contains "真实表的延续能不能测出来"
C12 | sha | T5\cl760_supp07_readthrough\GATE_CL759_CODEX_CONFIRM.md | ac7d8ceec9d5455bd3e93c451b9c35019291b5f7b7fd50673ea5a9e87556dd86
```
