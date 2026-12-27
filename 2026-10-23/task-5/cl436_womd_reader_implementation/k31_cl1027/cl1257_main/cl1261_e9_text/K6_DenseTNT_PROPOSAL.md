# CL1261｜DenseTNT K6 判据修订提案

Tier 1 - 弱植入可能掩盖接线错误。仅供本模型裁定，未签署、未运行。[C01][C02][N01]
Action: none
Kind: disclosure

沿用 C03 的 P0、P1a/b、P2、BREAK 构造及故障要求，流常数 125706。原生对数分数取首最大，仅敏感性视图对 S0 做稳定 softmax。复用输入回执，以下替换原判据。全规模正对照与合同 E9 安慰剂分开。[C01][C02][C03][C04][C05][N01]

**先核一致。** 每颗、每视图、每条件由独立程序按原折重作拟合侧 P10 中位校正及空层 P3 回退、嵌套调参与严格出手门。N6 按拟合轴和步长兑现，S 只在替换中选首最大，对校正后残差兑现。弃权或无资格退回 C-eval。参考值是该策略在外折实际可得的收益，校正可能吸收植入，原幅度和原生菜单上限均不能替代。[C02][C03][C04][N01]

键、选择、弃权、CV 门及支持须一致，沿用逐窗和汇总毫米量绝对差不超过百万分之一毫米。任一不符记程序不一致，先停查。删去原恢复率门，同支持下它由一致性和原增量下限推出，不另证恢复。[C01][C03][N01]

**再判信号。** W4 为 N6 减 C-eval，W2 为 S 减 N6，均取收益差在全部最终窗等权配对均值，单位 mm。用独立复算点值，令 a、b 为 P1a、P1b 的 W4 各减 P0 的 W4，c 为 P2 的 W2 减 P0 的 W2。建议 P0 两项绝对值各不超 B，a、c 均至少 M 且 b 大于 a。P2 须实际覆盖 S 选中分支。真实 W2 不预设方向。[C02][C03][C04][N01]

**数值待定。** B 限制空效应偏离，M 是最低可辨增量。原 5 和 10 mm 仅参照单轴微扰及其两倍，推不出校正后的空效应界或策略增益。BREAK 残余界 R 也缺依据。建议按本模型可容忍的空效应、残余和最小有意义增量事前分别定值，B、R 非负且均小于 M。未定不启动，不按结果倒定。[C01][C03][C04][N01]

**打断。** 原分层置换贯穿拟合、调参、评分。对打断版相对同一 P0 重算 a、b、c，各取绝对值。均不超 R 才支持衰减。超过 R 但低于 M 为残余未清，达到 M 记同向保留或反向异常，两类均不认证。P2 换入位移可能离开接收窗菜单，衰减也不能排除菜单错配。[C01][C03][C04][N01]

**分别报告。** 逐颗核原 CV 门及正反分支，不预设都过门。门未过或支持不齐、分支未触发、信号或打断条件不足，记相应证据不足，不能据此判程序错。条件齐备且一致才记该颗该视图诊断成功。主视图 F0-29 单判，F0-36 另列，不能互补或跨模型抵扣。[C01][C02][C03][C04][N01]

三颗完成后，各条件仅用本条件过门种子，先逐窗平均再共用配对重抽，核联合点值和区间。至少两颗且比较两侧过门集合、场景一致，才按同一规则判联合信号，否则该比较证据不足。仅一颗报单颗、无 W 状态，无过门仅归档。联合成功不覆盖单颗缺口。[C02][C06][N01]

```claims
C01 | sha | T5\cl1261_womd_e9_scientific_review\REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.md | 444d6a3795ca5567f4cba9b430451096733e16720fef526a360a10538eaf6ddf
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
N01 | nocode | 候选参数与验收建议、未运行部分及判断边界，待逐模型裁定。
```
