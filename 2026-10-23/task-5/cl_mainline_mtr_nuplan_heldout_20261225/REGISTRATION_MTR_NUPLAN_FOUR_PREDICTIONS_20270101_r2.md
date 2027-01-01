# MTR nuPlan 留出｜四条探索性读前预测
Tier 3 - 留出接标签后无法恢复事前性。保留批准原文和首个仓库版本，逐条报告 [N01]。
Action: none
Kind: registration

台北时间 2027-01-01 12:28。本页只登记预测。原有三成预测继续独立判定。主终点 N6 减 C-med、关键次要终点 S 减 N6、已有冻结动作、误差尺度与读数权限均不变 [C1][C2][C3][N01]。

## 批准原文

本登记以同一提交中的[五行原文](MTR_NUPLAN_FOUR_PREDICTIONS_ORIGINAL_20270101.txt)为准。逐字摘自批准记录第二项，保留引文符号与原始换行。原文 SHA-256 为 `51bec5265eb9017c629151dc7368d4f30556b7aa73ffc98000458441087dcf6e` [C4][C5]。

本页代替本地未发布的排版草稿。将引文与下列计算说明分开，保证引文内不插入核验标注。预测和判据未改 [N01]。

## 与已定输出的对应

按正式账三秒首选轨迹平均位移误差计算。用左臂相对右臂的误差下降表示收益。各自支持内，录制内窗等权，车日内录制等权，车日等权，三颗等权。用未舍入的合并结果。比例按均值之比。既定缺测规则不变 [C6][C7][C8][C9][C2][N01]。

1. 在全体合格窗取 RESULTS.json 中 tables 的 S-C-med 合并点值作 W1，除以 supplement/INDEX.json 中 tables.formal.donor.full.H_C.average。该上界逐窗允许不动，没有合法替换的窗保留在全窗分母 [C6][C10][C8][C2]。
2. 用同一补表的 tables.formal.donor.ratios.H_C.average.ratio。两端都限三颗均有供体的可替换窗。逐颗从异车日同速度档按原生误差名次就近抽供体，按本窗校准误差尺度构造伪目标后重新择优。分母取这个共同支持上的原上界 [C2][C10][C8][C11]。
3. 用 RESULTS.json 中 tables 的 S-A-S 合并点值。S 开门时取封存菜单上的均匀平均误差为对照，关门时两方同取校准输出。差按全体合格窗汇总，保留关门窗 [C7][C6]。
4. 用 RESULTS.json 中 tables 的 S-N6 和 descriptive.formal 的 S-CG(F0)，各取 average。前者点值须正，两项各自的 day.high 和 cluster.high 均须严格低于开发集预锁的 delta_mtr_mm。合取判一条，逐个条件同时列明。CG_S 只作同参诊断 [C6][C9][C7][C3][C2][N01]。

严格比较，等于界线不满足对应条件。分母不正、缺值或带不可用时不填补。合取已有反例即不成立，否则缺必要量时记未定。四条不合成一个检验，命中不改变原终点解释 [N01]。

原文来源的 SHA-256 为 `477ef3cdccaa011a588b7bb6fcfc6b59388a9f4dcc8117bdb125c9a435f5e015`。文证依第七版核阅规则办理 [C5][C12]。

```claims
C1 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\REGISTRATION_NUPLAN_CG30_20261231.md | a7730a1d830e91bdcb62ddfeea3a757148ee47251c1ead6299c09cf03acad8de
C2 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C3 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C4 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\MTR_NUPLAN_FOUR_PREDICTIONS_ORIGINAL_20270101.txt | 51bec5265eb9017c629151dc7368d4f30556b7aa73ffc98000458441087dcf6e
C5 | sha | T5\cl_mainline_private_20261226\mtr_nuplan_heldout_20270101\APPROVAL_THREE_ITEMS_20270101.md | 477ef3cdccaa011a588b7bb6fcfc6b59388a9f4dcc8117bdb125c9a435f5e015
C6 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | a25d0f06ce256ef23069ec752168ee5f766b553e2796f1e9e554522fe799750f
C7 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\postlabel_analysis_mtr.py | b74fd111929755a4e8b1aa2160e3f26a13900d728273002e82a30518bd020c1a
C8 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\core_n.py | f1e2427a0702977caefd5c36726b02a6519c64313c4eb8dbb907205a8161feb0
C9 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\compare_n.py | e30fa89e5b9a41a882f383d36525342bf83eed333e7bfcffa25a7ad00ebad2a0
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_o.py | 58c53a25e8ec813706e6d991ca8c3abd3a755987d4f1e1f900e214114deb0041
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join3.py | 1bb8497ba76ebdc725ca6b32c21d8013de5496086649937a8b9bc2ce10bc8b99
C12 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
N01 | nocode | 批准记录第二项逐字独立成件，文中仅说明登记范围、既定量与对应的严格判读，不批准实验或接触标签。
```
