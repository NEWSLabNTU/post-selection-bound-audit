# MTR nuPlan 留出 · 固定换出名次比较

Tier 3 - 标签打开后不能补记事前证据。保留首版和首次访问时间 [N01]。
Action: none
Kind: registration

**本版登记选取规则和配对比较。三颗的具体名次尚未计算或发布。** 规则与三个整数分别以实际提交时点计。只有在首次打开留出标签之前公开的整数才算读前名次，赶不上就将该比较标为读后。该项不延后主线，不改变原四条预测、终点或读数权限 [C7][N01]。

## 开发集选取

20261006、20261007、20261008 各选一个名次。唯一输入是原 Δ_MTR 锁中各颗正式开发评分的 ACTIONS.jsonl 与 WINDOWS.jsonl，以锁内对应的文件摘要为准。原生菜单上的换出名次沿用已有槽位号 1 至 31，不再排序。只用可评分且可合法替换的窗，不按 S 是否出手筛选 [C2][C3][C4][N01]。

用原生不替换的三秒首选轨迹平均位移误差，减去原生替换的对应误差，单位 mm。对每一窗和每个名次 k，固定换出 k，在本窗全部合法换入上等权平均这个差，记作 r(w,k)。先在录制内等权平均窗，再在车日内等权平均录制，最后等权平均车日。每颗取该均值最大的 k，未作显示舍入，并列取较小的 k。各层用二进制双精度的 math.fsum 除以项数。冻结的开发集选取程序 SHA-256 为 `718697007e266b6b3b1734b8bd2985cbe0ed30e078183614b5ceea6865bcc840` [C1][C2][C3][C5][N01]。

## 留出比较

沿用冻结的 S 是否出手及原动作的换出槽位。双方均用原生菜单，均匀换入。S 出手时，配对差为 r(w,S 的换出名次) 减 r(w,本颗固定名次)。S 未出手时双方相同，差记零，保留在登记全窗权重中。依原缺测规则和层级权重逐颗汇总，再三颗等权合并，给出原车日带与聚类带。另列正、零、负窗占比及非零差的四分位 [C5][C6][C7][N01]。

两带均高于零支持动态换出胜过这条固定规则，两带均低于零支持这条固定规则胜出，其余报未分出。比较只涉及既定出手窗上的换出名次，不能判断出手门、选换入对象的价值或其他固定规则的优劣 [N01]。

```claims
C1 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\fixed_rank_0102\native_rank_from_dev.py | 718697007e266b6b3b1734b8bd2985cbe0ed30e078183614b5ceea6865bcc840
C2 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\registered_scores.py | cf046893ca79156f15fa8f1ae7b65016f33ba54bf2b355f815c3a26c1ba9222d
C3 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\delta\delta_mtr_lock.py | d3d5cba62afcf58a692c9427fdfb954d6e21725a674359eeefd3e55fa401cec4
C4 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C5 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\compare_n.py | e30fa89e5b9a41a882f383d36525342bf83eed333e7bfcffa25a7ad00ebad2a0
C6 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\core_n.py | f1e2427a0702977caefd5c36726b02a6519c64313c4eb8dbb907205a8161feb0
C7 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\REGISTRATION_MTR_NUPLAN_FOUR_PREDICTIONS_20270101_r2.md | 3fca8cb5891d1457a07282af65668bb0fcf8fb91eef934e49062b52a87c5aa67
N01 | nocode | 本次固定的是分析定义及选取程序的身份。三个整数的发布状态另按首个可核提交和原访问时间记载，不发布开发集或留出集分数。
```
