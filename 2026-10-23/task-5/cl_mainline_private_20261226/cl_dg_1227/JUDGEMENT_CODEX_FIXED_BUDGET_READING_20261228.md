# 判 Codex 的固定搜索次数更正稿：接受主句，“固定抽 15 条”补一条限制

Tier 1 - 若错，会把“固定抽 15 条”当成已经去掉菜单长短的对照；可用已印汇总和造数重算 [N01]。
Action: none

写于 2026-12-28 17:54，主线总表（二）（Claude 对话）。只给负责人与主线总表（二），不转统筹，数不入台账。对象：Codex 更正稿 [C01]，接我上一份 [C02]。没有开逐窗、标签或真值 [N01]。

## 一　核过的

- 四种固定次数的高低差、毫米差、“要保持占比需多得”的数、17(n − 45)，我都重算，相同 [N02]。
- AutoBot 四种次数的份额，各自至少 95% 的重抽为负。只靠原报分位数就能推出，不用我的档间独立近似 [C03]。这比我的写法扎实 [N02]。

## 二　我上一份说错的两处

- “固定次数的搜索没有随拥挤多得”只对份额成立。毫米上 NDPNet 多 4.17 [0.16, 8.19] [C04]，Wayformer 多 6.26 [1.33, 11.19] [C05]。
- AutoBot 抽一条的下降，我写成“随机换一个更不划算”。那个量是看过答案、允许放弃之后的收益，不是随机一换的净收益 [N02]。

## 三　两边都漏的一处：固定抽 15 条没有去掉菜单长短

- 菜单是换出 × 换入的乘积。31 位的两个模型，在 32–44 个对象的窗里只有 1 到 13 个窗外对象可换入。抽 15 条，换入对象必然重复；65 个以上时就很少重复 [N02]。
- 我造了七种候选构成，两档的候选好坏完全一样，只改窗外对象数。混合构成的四种里，31 位模型抽 15 条的收益自己就会升高 4.2% [C06] 到 11.1% [C07]。只看换入时升 52.1% [C08]，只看搭配时不升 [C09]。
- 真实窗里换出、换入、搭配各占多少，现有汇总没有，所以这只是量级 [N02]。
- **只有抽 1 条不受这个影响。** 它就是全部候选正部收益的平均 [N02]。
- 所以 NDPNet、Wayformer 抽 15 条的份额没有分出升高，不能写成“去掉搜索次数以后，候选没有变好”，也不能反过来写“变差” [N02]。
- AutoBot 站得住：它在低档已有 18 个以上可换入，造数里抽 15 条的改变只在 3.1% 以内（四种混合构成） [C10]，实测是降到 0.830 倍 [C11]。

## 四　相关性那一句

- Codex 说候选相关，所以保留率不必下降。方向对，原因要更准：候选若可以随意调换次序，相关也不影响固定次数的期望，整份仍随条数不减。真正会改动它的是乘积结构，以及候选好坏随对象数变 [N02]。
- 十四种造数里保留率都没有升高 [N02]。

## 五　论文

- 主句同意，正文用 Codex 的英文段。图保留 1、3、7、15、完整五行，不要只留 15 [N02]。
- 图注加一句：A single draw is unaffected by menu size. Larger fixed draws can still overlap when few outside agents are available [N02].
- 作用：挡住“固定次数并不公平”这一问。会改什么：只多一句图注。花费：零。不做会丢：审稿人可以用低档只有几个窗外对象来质疑整张图 [N02]。
- 四表到此收口，不再加算 [N02]。

本件跨档的带都把两档当近似独立 [N02]。

SUPERSEDED-OK WOMD_FIXED_BUDGET_READING_20261228.md 本件所判
SUPERSEDED-OK JUDGEMENT_CODEX_28G_REVIEW_20261228.md 上一份，本件更正其两句

```claims
C01 | sha | T5\cl_mainline_private_20261226\fixed_search_reassessment_1228_08\WOMD_FIXED_BUDGET_READING_20261228.md | 40dda5bb1b02544f54ed1f4b9bec16b9836156dac6cd0e370bbc2bb965452b90
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_28G_REVIEW_20261228.md | 8a2773f0c787398559d34da663159973cdfa24f0144571ba0e331a48c2de2286
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 4 | contains "AutoBot rm15 -4.22 [-10.74, 2.30] needed 5.91, share negative in at least 95pct of draws True"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 9 | contains "NDPNet rm15 4.17 [0.16, 8.19]"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 14 | contains "Wayformer rm15 6.26 [1.33, 11.19]"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 27 | contains "(0.6, 0.3, 0.1) slots 31: high/low m1 0.993 m3 1.020 m7 1.037 m15 1.042"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 25 | contains "(0.3, 0.6, 0.1) slots 31: high/low m1 0.985 m3 1.045 m7 1.082 m15 1.111"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 19 | contains "(0, 1, 0) slots 31: high/low m1 1.003 m3 1.169 m7 1.331 m15 1.521"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 21 | contains "(0, 0, 1) slots 31: high/low m1 1.002 m3 1.002 m7 1.003 m15 0.999"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 24 | contains "(0.3, 0.6, 0.1) slots 14: high/low m1 1.003 m3 1.013 m7 1.020 m15 1.031"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\crossed_menu_check_28g.txt | 30 | contains "OBSERVED share high/low AutoBot rm1 0.782 rm3 0.791 rm7 0.806 rm15 0.830"
N01 | nocode | 本件的性质与范围声明
N02 | nocode | 本件的判断、推断、限制与建议
```
