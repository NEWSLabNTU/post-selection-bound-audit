# 把关记录 CL1009 补记 r2：留出线 7b 解读件改版后的重新绑定 [C01]

Tier 1 - 判错的代价是论文引用了与汇总原件不符的补充数；恢复途径：汇总在本机、带摘要，解读可重做，不涉及再读标签 [N01]。
Action: none
写于 2026-12-11 2026-12-11 14:41，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件补充 GATE_CL1009_7B_HELDOUT_READING.md（绑定旧版解读件 cdf79483…），原件不改；本件只管改版带来的差异 [N01]。

## 1 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 新版解读件摘要 | 解读件 [C01]，回执第 3 份 RESULT: PASS | 一致 [N01] |
| 差异文件 | 差异文件 [C02]，我逐行读完 | 改动四处：加改版说明、(b) 补构造与端点、(c) 补 dev 的 L 与 S2 一句、删第 7 节一条未核；另加 8 条 claims。无其他改动 [N01] |
| minADE@6 下 N6 − C-med 的 12 个带端点 | 汇总 b.json [C03][C04][C05]，我用脚本遍历读出 | 12 个都与解读件相符，舍入都朝外 [N01] |
| 构造说明的出处 | 补充计划第 56 行 [C06] | 相符 [N01] |
| dev 的 L 三个值 | CL490 结果 [C07][C08][C09] | 相符 [N01] |
| 不写位置句 | 补充计划第 80 行 [C10] | 执行方做法正确 [N01] |

## 2 我的错

- 我 14:33 转给 7b 的第 2 点要它写“两条带都在零以下”，同一点又说“只列端点，不写位置句”，两句相抵；而且计划第 4 节本来就禁止位置句 [C10]。执行方只列端点是对的。此错属已有规则覆盖（写转发语前没对照管辖计划），TALLY 加一 [N01]。

## 3 遗留

- 解读件 (c) 末句写“S2 等负责人定”。负责人对 S2 写法的答复记在台账 12-11 14:27 条，本件不转述其原话；解读件这一句由统筹另行告知 7b 原地改 [N01]。
- 未读：无。本次差异涉及的原件都已打开 [N01]。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 404741700013c7b75c0f5047bd55725d3ca1d3b441500850a76088afb6347173
C02 | sha | T5\cl999_heldout_protected_build_prep\DIFF_READING_7B_cdf79483_to_r2.txt | 24b5ec3b2d338d7417b9bcd1879a12d25c34d17172758572d1d56179bac7749c
C03 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "-0.7345566445123506"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "-0.513643161893931"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "-0.06491530987924121"
C06 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 56 | contains "本计划把同一平移施加到所在动作的全部 6 个模态上"
C07 | line | T5\cl490_anchor_step2\RESULTS_CL490.json | 4614 | contains "0.9215336602764155"
C08 | line | T5\cl490_anchor_step2\RESULTS_CL490.json | 4770 | contains "0.9185323912488295"
C09 | line | T5\cl490_anchor_step2\RESULTS_CL490.json | 4926 | contains "0.9130928465368154"
C10 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 80 | contains "不说相对 0 或 Δ 的位置"
N01 | nocode | supplement to the gate record after the reading was revised in place; lists what was rechecked
```
